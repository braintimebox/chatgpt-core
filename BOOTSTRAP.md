# Custom Instructions Bootstrap

The Core candidate is [CI_1500.txt](bootstrap/CI_1500.txt), a single entry point within 1500 characters including whitespace. Its canonical text is generated from [policy.json](bootstrap/policy.json). It loads the versioned Core contract, route registry and required GitHub modules for substantive tasks.

Validate using `python scripts/validate.py`. Draft tests use one exact revision; a tagged release and live acceptance are required for production installation. The shared parity gate is [docs/PARITY_3.2.3.md](docs/PARITY_3.2.3.md).
