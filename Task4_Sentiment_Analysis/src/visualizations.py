
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path


def create_visualizations(df, output_dir):

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Overall sentiment distribution
    sentiment_counts = (
        df["predicted_sentiment"]
        .value_counts()
        .reindex(
            ["positive", "neutral", "negative"],
            fill_value=0
        )
    )

    plt.figure(figsize=(9, 6))

    sns.barplot(
        x=sentiment_counts.index,
        y=sentiment_counts.values,
        hue=sentiment_counts.index,
        palette="Set2",
        legend=False
    )

    plt.title("Overall Sentiment Distribution")
    plt.xlabel("Sentiment")
    plt.ylabel("Number of Tweets")

    plt.tight_layout()

    plt.savefig(
        output_dir / "sentiment_distribution.png",
        dpi=300
    )

    plt.close()

    # 2. Sentiment by airline
    if "airline" in df.columns:

        airline_sentiment = pd.crosstab(
            df["airline"],
            df["predicted_sentiment"]
        )

        airline_sentiment = airline_sentiment.reindex(
            columns=["positive", "neutral", "negative"],
            fill_value=0
        )

        airline_sentiment.plot(
            kind="bar",
            stacked=True,
            figsize=(12, 6),
            color=["#55A868", "#C7C7C7", "#C44E52"]
        )

        plt.title("Sentiment Distribution by Airline")
        plt.xlabel("Airline")
        plt.ylabel("Number of Tweets")
        plt.xticks(rotation=25)
        plt.tight_layout()

        plt.savefig(
            output_dir / "airline_sentiment.png",
            dpi=300
        )

        plt.close()

    # 3. Emotion distribution
    emotion_columns = [
        "anger", "anticipation", "disgust", "fear",
        "joy", "sadness", "surprise", "trust"
    ]

    emotion_counts = df[emotion_columns].sum().sort_values(
        ascending=False
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=emotion_counts.index,
        y=emotion_counts.values,
        hue=emotion_counts.index,
        palette="magma",
        legend=False
    )

    plt.title("Emotion Detection Using NRC Lexicon")
    plt.xlabel("Emotion")
    plt.ylabel("Matched Emotion Words")
    plt.xticks(rotation=25)
    plt.tight_layout()

    plt.savefig(
        output_dir / "emotion_distribution.png",
        dpi=300
    )

    plt.close()

    # 4. Sentiment percentage by airline
    if "airline" in df.columns:

        proportions = pd.crosstab(
            df["airline"],
            df["predicted_sentiment"],
            normalize="index"
        )

        proportions = proportions.reindex(
            columns=["positive", "neutral", "negative"],
            fill_value=0
        )

        proportions.plot(
            kind="bar",
            stacked=True,
            figsize=(12, 6),
            color=["#55A868", "#C7C7C7", "#C44E52"]
        )

        plt.title("Sentiment Percentage by Airline")
        plt.xlabel("Airline")
        plt.ylabel("Proportion")
        plt.ylim(0, 1)
        plt.xticks(rotation=25)
        plt.tight_layout()

        plt.savefig(
            output_dir / "airline_sentiment_percentage.png",
            dpi=300
        )

        plt.close()
