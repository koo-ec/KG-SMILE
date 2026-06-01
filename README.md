# KG-SMILE

KG-SMILE is an early-stage research project for explainable Knowledge Graph Retrieval-Augmented Generation. It explores how perturbations in knowledge graphs influence generated responses and how those changes can be measured with explainability, stability, fidelity, and accuracy metrics.

The project focuses on GraphRAG and KG-RAG workflows for high-stakes settings such as cybersecurity, healthcare, law, and other domains where transparent retrieval and reasoning matter.

## Project Status

This repository currently contains package skeletons, notebooks, figures, and documentation for KG-SMILE experiments. New reusable code should be added through focused pull requests and covered with tests where possible.

## Features

- Graph-based retrieval with structured knowledge graphs
- Perturbation-based explainability for nodes, edges, and triples
- Fidelity metrics such as cosine similarity, Wasserstein distance, inverse Wasserstein distance, and hybrid scores
- Accuracy, stability, consistency, and time-complexity analysis notebooks
- Pre-prompt and chain-of-thought experimentation for query refinement
- Visualization assets for explanation results

## Installation

Install the package from the repository root:

```bash
python -m pip install .
```

For local development, install the editable package with development tools:

```bash
python -m pip install -r requirements-dev.txt
```

## Configuration

Some notebooks call the OpenAI API. Set the API key in your environment or in a local `.env` file:

```bash
OPENAI_API_KEY=your_api_key_here
```

Use [.env.example](.env.example) as a template. Do not commit real credentials, private datasets, or generated outputs that expose sensitive information.

## Notebooks

The experimental notebooks are in [docs/Notebook](docs/Notebook):

- Accuracy
- Consistency
- Cross-model evaluation
- Chain-of-thought and pre-prompting
- Fidelity against number of perturbations
- Faithfulness
- Stability
- Time complexity

## Development

Run the local checks before opening a pull request:

```bash
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
python -m unittest discover Tests
python -m build
```

## Documentation

- Project documentation: [docs](docs)
- Notebook notes: [docs/Notebook](docs/Notebook)
- Figures: [docs/Figures](docs/Figures)

## Data and Security

KG-SMILE experiments may use API-backed models, knowledge graph datasets, and generated model outputs. Keep credentials in environment variables, document dataset sources and licenses, and do not commit private or sensitive data.

## Contributing and Security

Please read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md) before opening issues or pull requests.

## License

KG-SMILE is available under the Apache License 2.0.
