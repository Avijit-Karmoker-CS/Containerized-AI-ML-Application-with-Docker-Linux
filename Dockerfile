# ---------------------------------------------------------------------------
# Dockerfile — Containerized AI/ML Sentiment Analysis App
#
# Goal: produce a small, reproducible image that trains and runs the
# sentiment classifier the same way on any machine with Docker installed,
# regardless of the host's Python version or installed packages.
# ---------------------------------------------------------------------------

# Use a slim, official Python base image to keep the final image small
# and reduce the attack surface compared to a full OS image.
FROM python:3.12-slim

# Set metadata about the image (visible via `docker inspect`).
LABEL maintainer="Avijit Karmoker" \
      description="Containerized Python AI/ML sentiment analysis app"

# Set the working directory inside the container. All subsequent
# instructions (COPY, RUN, CMD) run relative to this path.
WORKDIR /app

# Copy only the dependency file first. Docker caches image layers, so if
# requirements.txt hasn't changed between builds, this layer (and the
# pip install below) is reused instead of re-run — this speeds up rebuilds
# significantly during development.
COPY app/requirements.txt .

# Install Python dependencies.
#   --no-cache-dir  -> don't store pip's download cache in the image,
#                      keeping the final image smaller.
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of the application source code.
COPY app/ .

# Document which behavior this container provides by default. This does
# not publish a network port (the app is a CLI tool, not a server), so no
# EXPOSE instruction is needed here.

# Run the app in interactive mode by default so a plain `docker run -it`
# drops the user straight into the classification prompt. Individual text
# can still be classified by overriding the command, e.g.:
#   docker run --rm sentiment-app "This works great"
ENTRYPOINT ["python", "sentiment_app.py"]
CMD ["--interactive"]
