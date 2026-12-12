import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate import validate, resolve_route, resolve_plan

class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for path in ("CORE_CONTRACT.md", "LOAD_PROTOCOL.md", "CAPABILITY_MODEL.md",
                     "SKILLS_INTEGRATION.md", "ACCEPTANCE_TESTS.md", "BOOTSTRAP.md",
                     "VERSION.json", "COMMON.md", "registry", "bootstrap", "skills", "profiles", "workflows"):
            source = ROOT / path
            dest = self.root / path
            if source.is_dir():
                shutil.copytree(source, dest)
            else:
                shutil.copy2(source, dest)

    def json_edit(self, name, edit):
        path = self.root / name
        data = json.loads(path.read_text(encoding="utf-8"))
        edit(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_baseline_and_core_only(self):
        self.assertEqual(validate(self.root), [])
        routes = json.loads((self.root / "registry/routes.json").read_text())
        self.assertEqual(resolve_route(routes, "unmapped"), "CORE_ONLY")

    def test_x_route_resolves_to_existing_skill(self):
        routes = json.loads((self.root / "registry/routes.json").read_text())
        self.assertEqual(resolve_route(routes, "x_status"), "2010")
        source = (self.root / "skills/2010_source_capture.md").read_text()
        for requirement in ("api.fxtwitter.com/2/status/{status_id}", "up to one credit",
                            "Free-only overrides", "verify exact post ID", "actual credit receipt"):
            self.assertIn(requirement, source)

    def test_explicit_intent_retains_primary_and_source_helper(self):
        routes = json.loads((self.root / "registry/routes.json").read_text())
        self.assertEqual(resolve_plan(routes, "architecture", "ordinary_url", True),
                         {"primary": "2002", "workflow": None, "supporting": ["2010"]})
        self.assertEqual(resolve_plan(routes, "research", "youtube_community_post", True)["supporting"], ["2010"])

    def test_distinct_source_workflows(self):
        routes = json.loads((self.root / "registry/routes.json").read_text())
        self.assertEqual(resolve_route(routes, "file_data"), "2005")
        self.assertEqual(resolve_route(routes, "food_photo"), "3001")
        self.assertEqual(resolve_route(routes, "youtube_video"), "W01")
        self.assertEqual(resolve_route(routes, "saved_youtube_notes"), "W01")
        self.assertEqual(resolve_plan(routes, "youtube_community_post"),
                         {"primary": "2010", "workflow": "W02", "supporting": ["2003", "2008"]})

    def test_unreachable_module_rejected(self):
        self.json_edit("registry/routes.json", lambda d: d.update(routes=[r for r in d["routes"] if r["intent"] != "architecture"]))
        self.assertTrue(any("unreachable module: 2002" in e for e in validate(self.root)))

    def test_unresolved_workflow_rejected(self):
        self.json_edit("registry/routes.json", lambda d: d["routes"][1].update(workflow="missing"))
        self.assertTrue(any("unresolved workflow" in e for e in validate(self.root)))

    def test_missing_registry(self):
        (self.root / "registry/routes.json").unlink()
        self.assertTrue(validate(self.root))

    def test_mixed_revision(self):
        self.json_edit("registry/modules.json", lambda d: d.update(core_version="other"))
        self.assertTrue(any("mixed" in e for e in validate(self.root)))

    def test_bootstrap_drift_and_length(self):
        p = self.root / "bootstrap/CI_1500.txt"
        p.write_text("x" * 1501)
        errors = validate(self.root)
        self.assertTrue(any("drift" in e for e in errors))
        self.assertTrue(any("length" in e for e in errors))

    def test_route_conflict(self):
        def edit(d):
            d["routes"] = [{"intent": "source", "primary": "x"},
                           {"intent": "source", "primary": "y"}]
        self.json_edit("registry/routes.json", edit)
        self.assertTrue(any("ambiguous" in e for e in validate(self.root)))
        with self.assertRaises(ValueError):
            resolve_route(json.loads((self.root/"registry/routes.json").read_text()), "source")

    def test_external_dependency(self):
        self.json_edit("VERSION.json", lambda d: d.update(external_runtime_dependencies=["external"]))
        self.assertTrue(any("external mandatory" in e for e in validate(self.root)))

    def test_cycle_and_missing_dep(self):
        def edit(d):
            d["modules"] = [
                {"id": "a", "name": "a", "version": "1", "type": "skill",
                 "purpose": "test", "path": "a.md", "dependencies": ["b"]},
                {"id": "b", "name": "b", "version": "1", "type": "skill",
                 "purpose": "test", "path": "b.md", "dependencies": ["a", "missing"]}]
        (self.root/"a.md").write_text("a")
        (self.root/"b.md").write_text("b")
        self.json_edit("registry/modules.json", edit)
        errors = validate(self.root)
        self.assertTrue(any("cycle" in e for e in errors))
        self.assertTrue(any("missing dependency" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
