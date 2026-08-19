# Containerized AI/ML Application with Docker & Linux

A small Python AI/ML application (text sentiment classification) packaged
into a Docker container to produce a consistent, reproducible deployment
environment. Built as part of my ongoing work toward AI infrastructure,
containerization, and high-performance computing skills.

## What this project demonstrates

- Structuring a Python AI/ML application for containerized deployment
- Writing a clean, layer-aware `Dockerfile`
- Managing dependencies with `requirements.txt` inside an isolated environment
- Building, running, and testing an application inside a Docker container
- Basic Linux command-line workflow (build, run, exec, logs)

## Architecture

```
             ┌─────────────────────────────────────────┐
             │              Docker image                │
             │                                           │
  build  ──▶ │   python:3.12-slim (base layer)          │
             │        │                                  │
             │        ▼                                  │
             │   requirements.txt ──▶ pip install        │
             │        │                                  │
             │        ▼                                  │
             │   app/ (sentiment_app.py, data.py)         │
             └─────────────────┬─────────────────────────┘
                                │  docker run
                                ▼
                     ┌────────────────────┐
                     │  Running container  │
                     │  trains model in-   │
                     │  memory at startup  │
                     │  and classifies     │
                     │  input text          │
                     └────────────────────┘
```

The application trains a lightweight TF-IDF + Naive Bayes sentiment
classifier on startup using scikit-learn, then classifies text passed in
either as a command-line argument or through an interactive prompt.

## Project structure

```
docker-ai-project/
├── Dockerfile
├── .dockerignore
├── README.md
└── app/
    ├── sentiment_app.py   # CLI entry point, model pipeline, prediction logic
    ├── data.py            # small labeled training dataset
    └── requirements.txt   # Python dependencies (scikit-learn)
```

## Running locally without Docker (for development)

```bash
cd app
pip install -r requirements.txt
python sentiment_app.py "This tool has been incredibly reliable"
```

## Building and running with Docker

Build the image:

```bash
docker build -t sentiment-app .
```

Run a single classification:

```bash
docker run --rm sentiment-app "This product completely changed my workflow"
```

Run in interactive mode (the default `CMD`):

```bash
docker run --rm -it sentiment-app
```

Verify the image was built and check its size:

```bash
docker images sentiment-app
```

## Example output

```
$ docker run --rm sentiment-app "This product completely changed my workflow"
Training sentiment model on startup...
Model trained on 20 labeled examples.

Input:      "This product completely changed my workflow"
Prediction: positive
Confidence: 0.68
```

## Design notes

- **Slim base image** (`python:3.12-slim`) keeps the image small and
  reduces the number of installed packages that would otherwise need to
  be tracked and patched.
- **Layer caching**: `requirements.txt` is copied and installed before
  the rest of the application code, so code changes don't force a full
  dependency reinstall on rebuild.
- **No network port exposed**: this app is a CLI tool rather than a web
  service, so the container doesn't publish a port. A future iteration
  could wrap this in a small Flask/FastAPI service and expose it for
  networked inference.
- **Reproducibility**: pinning `scikit-learn` to a specific version in
  `requirements.txt` means the container behaves the same on any host,
  regardless of what's installed locally.

## Possible extensions

- Wrap the model behind a REST API (Flask/FastAPI) and expose a port
- Add a `docker-compose.yml` for multi-service setups
- Swap the in-memory training step for a pre-trained model loaded from disk
- Add a CI workflow that builds and tests the image on every push
