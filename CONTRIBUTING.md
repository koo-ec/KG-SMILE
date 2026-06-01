# Contributing

Thank you for improving KG-SMILE. Contributions are welcome for KG-RAG methods, explainability metrics, evaluation notebooks, visualization, packaging, documentation, and tests.

## Before opening an issue

- Search existing issues and pull requests.
- Use the most specific issue template available.
- Do not open public issues for security vulnerabilities, leaked secrets, or sensitive data concerns; follow [SECURITY.md](SECURITY.md).
- Include dataset sources, licenses, and references when proposing data, knowledge graphs, papers, or methods.

## Development setup

```bash
python -m venv .venv
```

On Windows, activate the environment with:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, activate it with:

```bash
source .venv/bin/activate
```

Then install the project and development tools:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Local checks

```bash
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
python -m unittest discover Tests
python -m build
```

Use focused tests for small changes and broader tests when changing shared behavior. If you cannot run a check locally, mention that in the pull request.

## Code and notebook guidelines

- Keep public APIs backward compatible where practical.
- Add docstrings for public functions and include expected input types.
- Prefer established graph, machine learning, and scientific Python APIs over custom parsing when the project needs them.
- Keep notebooks reproducible and move reusable logic into the package when possible.
- Keep API keys and secrets in environment variables or a local `.env` file that is not committed.
- Clear or redact notebook outputs that expose secrets, private data, or credentials.

## Data and knowledge graph guidelines

- Include the original source, license, and citation for datasets or knowledge graphs.
- Do not add credentials, personal, sensitive, confidential, or unlawfully obtained data.
- Prefer small synthetic or public examples for tests and demos.
- Document preprocessing assumptions, entity/relation schemas, target questions, and known limitations.

## Pull requests

- Keep pull requests focused on one topic.
- Link related issues.
- Update documentation and tests with behavior changes.
- Describe validation commands and any known limitations.
