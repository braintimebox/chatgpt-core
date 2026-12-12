# Custom Instructions Bootstrap

One canonical Core contract, two generated entry points:
- [CI Lite (1500)](bootstrap/CI_1500.txt)
- [CI Full (5000)](bootstrap/CI_5000.txt)

Both are generated from [bootstrap/policy.json](bootstrap/policy.json) and must preserve the same hard gates. The extended text explains the gates, not a second runtime. Run `python scripts/validate.py` to validate the generated files and registry.

Operational use requires a tagged release as specified in LOAD_PROTOCOL.md. This work branch is provisional: for a draft test explicitly select one exact commit and load all mandatory files from it. Do not install either variant as a production release yet. Do not mix with the legacy chatgpt-skills bootstrap.
