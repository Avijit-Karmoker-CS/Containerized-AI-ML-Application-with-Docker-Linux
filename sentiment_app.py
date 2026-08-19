"""
sentiment_app.py

A small, self-contained AI/ML application that trains a text sentiment
classifier and serves predictions from the command line.

Why this project exists
------------------------
This app is intentionally lightweight (scikit-learn, no GPU, no external
API calls) so that it builds and runs quickly inside a Docker container.
The goal of the project is to demonstrate a clean, reproducible
containerization workflow for a Python/AI application, not to build a
state-of-the-art model.

Pipeline overview
------------------
1. A small labeled dataset of positive/negative sentences is defined in
   data.py (kept separate so the model logic and the data are decoupled).
2. TfidfVectorizer converts raw text into numeric feature vectors.
3. A Multinomial Naive Bayes classifier is trained on those vectors.
4. The trained pipeline (vectorizer + classifier) is used to score new,
   unseen text passed in from the command line.

Usage
-----
    python sentiment_app.py "This product completely changed my workflow"
    python sentiment_app.py --interactive
"""

import argparse
import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from data import TRAINING_TEXTS, TRAINING_LABELS


def build_pipeline() -> Pipeline:
    """
    Construct and train the sentiment analysis pipeline.

    Returns
    -------
    sklearn.pipeline.Pipeline
        A fitted pipeline that maps raw text -> "positive"/"negative".
    """
    pipeline = Pipeline(
        steps=[
            ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english")),
            ("classifier", MultinomialNB()),
        ]
    )
    pipeline.fit(TRAINING_TEXTS, TRAINING_LABELS)
    return pipeline


def classify(pipeline: Pipeline, text: str) -> tuple[str, float]:
    """
    Classify a single piece of text and return the predicted label
    along with the model's confidence for that label.

    Parameters
    ----------
    pipeline : Pipeline
        The fitted sentiment pipeline.
    text : str
        Raw input text to classify.

    Returns
    -------
    tuple[str, float]
        (predicted_label, confidence)
    """
    prediction = pipeline.predict([text])[0]
    probabilities = pipeline.predict_proba([text])[0]
    class_index = list(pipeline.classes_).index(prediction)
    confidence = probabilities[class_index]
    return prediction, confidence


def run_interactive(pipeline: Pipeline) -> None:
    """Read lines from stdin until the user types 'quit' or sends EOF."""
    print("Interactive mode. Type a sentence to classify, or 'quit' to exit.\n")
    while True:
        try:
            text = input("> ").strip()
        except EOFError:
            break
        if not text or text.lower() == "quit":
            break
        label, confidence = classify(pipeline, text)
        print(f"  sentiment: {label}  (confidence: {confidence:.2f})\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Classify the sentiment of a piece of text."
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to classify. Omit this and use --interactive for a prompt loop.",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Start an interactive classification session.",
    )
    args = parser.parse_args()

    print("Training sentiment model on startup...")
    pipeline = build_pipeline()
    print(f"Model trained on {len(TRAINING_TEXTS)} labeled examples.\n")

    if args.interactive:
        run_interactive(pipeline)
        return 0

    if not args.text:
        parser.print_help()
        return 1

    label, confidence = classify(pipeline, args.text)
    print(f'Input:      "{args.text}"')
    print(f"Prediction: {label}")
    print(f"Confidence: {confidence:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
