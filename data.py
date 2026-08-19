"""
data.py

A small, hand-labeled training set for the sentiment classifier used in
sentiment_app.py. Kept separate from the model code so the dataset can be
swapped out or extended without touching the pipeline logic.

This dataset is intentionally tiny (it's a portfolio/demo project, not a
production model). In a real deployment this would be replaced with a
much larger labeled dataset, likely loaded from a file or database rather
than hardcoded here.
"""

TRAINING_TEXTS = [
    # Positive examples
    "This product completely changed my workflow for the better",
    "I love how fast and reliable this application is",
    "Excellent support team, they solved my issue in minutes",
    "The new update made everything so much smoother",
    "Great value for the price, highly recommend",
    "This is exactly what I needed, works perfectly",
    "Fantastic experience from start to finish",
    "The interface is clean and easy to use",
    "Really impressed with the performance improvements",
    "Best tool I have used for this kind of work",
    # Negative examples
    "This app crashes every time I try to open it",
    "Terrible experience, nothing worked as advertised",
    "The support team never responded to my ticket",
    "Way too slow and full of bugs",
    "I regret purchasing this, complete waste of money",
    "The update broke features that used to work fine",
    "Confusing interface and poor documentation",
    "Constant errors made this unusable for my project",
    "Very disappointed with the quality of this product",
    "Would not recommend, it did not meet expectations",
]

TRAINING_LABELS = [
    "positive", "positive", "positive", "positive", "positive",
    "positive", "positive", "positive", "positive", "positive",
    "negative", "negative", "negative", "negative", "negative",
    "negative", "negative", "negative", "negative", "negative",
]
