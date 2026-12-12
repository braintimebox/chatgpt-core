"""Validate the Core foundation; no network or paid integrations."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("CORE_CONTRACT.md", "LOAD_PROTOCOL.md", "CAPABILITY_MODEL.md",
            "SKILLS_INTEGRATION.md", "ACCEPTANCE_TESTS.md", "BOOTSTRAP.md", "COMMON.md")

def read_json(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))

def internal_file(root, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        return False
    p = Path(name)
    if ".." in p.parts:
        return False
    target = root / p
    try:
        target.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return target.is_file()

def resolve_route(routes, intent):
    matches = [r for r in routes["routes"] if r["intent"] == intent]
    if len(matches) > 1:
        raise ValueError("ambiguous intent: " + intent)
    return matches[0]["primary"] if matches else routes["default"]

def resolve_plan(routes, intent, source_type=None, needs_source=False):
    """Resolve normalized intent; actual language classification remains a live test."""
    primary = resolve_route(routes, intent)
    selected = next((r for r in routes["routes"] if r["intent"] == intent), {})
    supporting = list(selected.get("supporting", []))
    if needs_source:
        helper = routes.get("source_helpers", {}).get(source_type)
        if not helper:
            raise ValueError("unresolved required source helper: " + str(source_type))
        if helper != primary and helper not in supporting:
            supporting.insert(0, helper)
    return {"primary": primary, "workflow": selected.get("workflow"), "supporting": supporting}

def required_paths(registry, plan, overlays=()):
    """Static load-set calculation; actual execution order is defined by the workflow."""
    ids = {m["id"]: m for m in registry["modules"]}
    ordered, seen, visiting = [], set(), set()
    def add(mid):
        if mid in (None, "CORE_ONLY") or mid in seen:
            return
        if mid in visiting:
            raise ValueError("dependency cycle: " + str(mid))
        if mid not in ids:
            raise ValueError("unresolved required module: " + str(mid))
        visiting.add(mid)
        for dep in ids[mid]["dependencies"]:
            add(dep)
        visiting.remove(mid)
        seen.add(mid)
        ordered.append(ids[mid]["path"])
    for mid in [plan["workflow"], *plan["supporting"], plan["primary"], *overlays]:
        add(mid)
    base = ["CORE_CONTRACT.md", "registry/routes.json", "registry/modules.json"]
    return base + (["COMMON.md"] if ordered else []) + ordered

def validate(root=ROOT):
    errors = []
    for path in REQUIRED:
        if not internal_file(root, path):
            errors.append("missing mandatory Core file: " + path)
    try:
        version = read_json(root, "VERSION.json")
        current = version["core_version"]
        for name in ("normative_contract", "loading_protocol", "capability_model",
                     "module_registry", "route_registry"):
            if not internal_file(root, version[name]):
                errors.append("missing version target: " + name)
        if version["external_runtime_dependencies"]:
            errors.append("external mandatory runtime dependencies")
        modules = read_json(root, version["module_registry"])
        routes = read_json(root, version["route_registry"])
        policy = read_json(root, "bootstrap/policy.json")
        if any(x != current for x in (modules["core_version"], routes["core_version"], policy["version"])):
            errors.append("mixed Core versions")
        if modules["schema_version"] != 1 or routes["schema_version"] != 1:
            errors.append("unsupported registry schema")
        if not isinstance(modules["modules"], list) or not isinstance(routes["routes"], list):
            raise ValueError("registry entries must be arrays")
        ids = {}
        paths = set()
        for m in modules["modules"]:
            for key in ("id", "name", "version", "type", "purpose", "path", "dependencies"):
                if key not in m:
                    raise ValueError("missing module field: " + key)
            mid, path = m["id"], m["path"]
            if mid in ids or path in paths:
                errors.append("duplicate module id/path: " + mid)
            ids[mid] = m
            paths.add(path)
            if m["type"] not in ("skill", "profile", "workflow"):
                errors.append("invalid module type: " + mid)
            if not internal_file(root, path):
                errors.append("missing/internal-only module path: " + str(path))
            if not isinstance(m["dependencies"], list):
                raise ValueError("dependencies must be an array")
            expected_dir = {"skill": "skills/", "profile": "profiles/", "workflow": "workflows/"}.get(m["type"])
            if expected_dir and not path.startswith(expected_dir):
                errors.append("module path outside owning directory: " + str(path))
        actual = {p.relative_to(root).as_posix() for folder in ("skills", "profiles", "workflows") for p in (root / folder).rglob("*.md") if p.is_file()}
        for path in sorted(actual - paths):
            errors.append("unregistered module file: " + path)
        for mid, m in ids.items():
            for rel in m.get("relationships", []):
                if rel.get("target") not in ids:
                    errors.append("unresolved relationship: " + mid + " -> " + str(rel.get("target")))
                if rel.get("type") not in {"handoff", "conditional", "context", "contract", "reference", "test"}:
                    errors.append("invalid relationship type: " + mid)
                if rel.get("type") == "conditional" and not rel.get("when"):
                    errors.append("missing relationship condition: " + mid)
                if rel.get("type") == "contract" and not (rel.get("contract") and rel.get("version")):
                    errors.append("missing relationship contract: " + mid)
        visiting, visited = set(), set()
        def visit(mid):
            if mid in visiting:
                errors.append("dependency cycle: " + mid)
                return
            if mid in visited:
                return
            visiting.add(mid)
            for dep in ids[mid]["dependencies"]:
                if dep not in ids:
                    errors.append("missing dependency: " + mid + " -> " + dep)
                else:
                    visit(dep)
            visiting.remove(mid)
            visited.add(mid)
        for mid in ids:
            visit(mid)
        if routes["default"] != "CORE_ONLY":
            errors.append("missing zero-extension CORE_ONLY default")
        intents = set()
        reachable = set()
        for route in routes["routes"]:
            intent, primary = route["intent"], route["primary"]
            if not isinstance(intent, str) or not intent:
                errors.append("invalid intent")
            if intent in intents:
                errors.append("ambiguous intent: " + str(intent))
            intents.add(intent)
            if primary not in ids or ids[primary]["type"] not in ("skill", "profile", "workflow"):
                errors.append("unresolved route: " + str(primary))
            reachable.add(primary)
            if "workflow" in route:
                workflow = route["workflow"]
                if workflow not in ids or ids[workflow]["type"] != "workflow":
                    errors.append("unresolved workflow: " + str(workflow))
                reachable.add(workflow)
            supporting = route.get("supporting", [])
            if len(supporting) != len(set(supporting)) or primary in supporting:
                errors.append("duplicate supporting route: " + intent)
            for helper in supporting:
                if helper not in ids:
                    errors.append("unresolved supporting route: " + str(helper))
                reachable.add(helper)
        for helper in routes.get("source_helpers", {}).values():
            if helper not in ids:
                errors.append("unresolved source helper: " + str(helper))
            reachable.add(helper)
        for overlay in routes.get("overlays", []):
            mid = overlay["module"]
            if mid not in ids or ids[mid]["type"] != "profile":
                errors.append("unresolved profile overlay: " + str(mid))
            for primary in overlay["primary"]:
                if primary not in ids:
                    errors.append("unresolved overlay primary: " + str(primary))
            reachable.add(mid)
        pending = [mid for mid in reachable if mid in ids]
        while pending:
            mid = pending.pop()
            for dep in ids[mid]["dependencies"]:
                if dep in ids and dep not in reachable:
                    reachable.add(dep)
                    pending.append(dep)
        for mid in sorted(set(ids) - reachable):
            errors.append("unreachable module: " + mid)
        for route in routes["routes"]:
            try:
                load_set = required_paths(modules, resolve_plan(routes, route["intent"]))
                if len(load_set) != len(set(load_set)) or not all(internal_file(root, p) for p in load_set):
                    errors.append("invalid required load set: " + route["intent"])
            except (ValueError, KeyError) as exc:
                errors.append("invalid required load set: " + str(exc))
        for filename, limit, lines in (
            ("bootstrap/CI_1500.txt", 1500, policy["common"]),
        ):
            actual = (root / filename).read_text(encoding="utf-8")
            expected = "\n".join(lines) + "\n"
            if actual != expected:
                errors.append("bootstrap drift: " + filename)
            if len(actual) > limit:
                errors.append("bootstrap length: " + filename)
            if "REF: " + version["candidate_ref"] not in actual or "Resolve once to commit SHA" not in actual:
                errors.append("bootstrap candidate ref drift: " + filename)
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        errors.append("invalid/incomplete foundation: " + str(exc))
    return errors

if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print("Core foundation: registry, revision, dependencies and bootstrap validated.")
