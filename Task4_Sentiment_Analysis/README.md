
from pathlib import Path
import sys
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from src.sentiment_analyzer import (
    clean_text,
    analyze_sentiment,
    detect_emotions,
    EMOTIONS
)

from src.visualizations import create_visualizations


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "raw" / "Tweets.csv"

OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


# Main function
def main():

    print("=" * 60)
    print("TASK 4: SENTIMENT ANALYSIS")
    print("=" * 60)

    # Load dataset
    if not DATA_PATH.exists():
        print("ERROR: Tweets.csv not found!")
        print(f"Expected location: {DATA_PATH}")
        sys.exit(1)

    df = pd.read_csv(DATA_PATH)

    print("\nDataset loaded successfully!")
    print("Total records:", len(df))

    # Validate columns
    if "text" not in df.columns:
        raise ValueError("Dataset must contain a 'text' column.")

    # Text preprocessing
    df = df.dropna(subset=["text"]).copy()

    df["cleaned_text"] = df["text"].apply(clean_text)

    print("\nText preprocessing completed!")

    # Sentiment analysis
    print("\nPerforming sentiment analysis...")

    sentiment_results = df["cleaned_text"].apply(
        analyze_sentiment
    ).apply(pd.Series)

    df = pd.concat(
        [df, sentiment_results],
        axis=1
    )

    print("Sentiment classification completed!")

    # Emotion detection
    print("\nDetecting emotions...")

    emotion_results = df["cleaned_text"].apply(
        detect_emotions
    ).apply(pd.Series)

    df = pd.concat(
        [df, emotion_results],
        axis=1
    )

    print("Emotion detection completed!")

    # Overall sentiment summary
    sentiment_summary = (
        df["predicted_sentiment"]
        .value_counts()
        .reindex(
            ["positive", "neutral", "negative"],
            fill_value=0
        )
        .rename_axis("Sentiment")
        .reset_index(name="Count")
    )

    sentiment_summary["Percentage"] = (
        sentiment_summary["Count"] / len(df) * 100
    ).round(2)

    sentiment_summary.to_csv(
        OUTPUT_DIR / "sentiment_summary.csv",
        index=False
    )

    print("\nSENTIMENT SUMMARY")
    print(sentiment_summary.to_string(index=False))

    # Airline-wise analysis
    if "airline" in df.columns:

        airline_summary = pd.crosstab(
            df["airline"],
            df["predicted_sentiment"]
        )

        airline_summary = airline_summary.reindex(
            columns=["positive", "neutral", "negative"],
            fill_value=0
        )

        airline_summary.to_csv(
            OUTPUT_DIR / "airline_sentiment_summary.csv"
        )

    # Emotion summary
    emotion_summary = pd.DataFrame({
        "Emotion": EMOTIONS,
        "Count": [
            df[emotion].sum()
            for emotion in EMOTIONS
        ]
    })

    emotion_summary.to_csv(
        OUTPUT_DIR / "emotion_summary.csv",
        index=False
    )

    # Model evaluation using original labels
    if "airline_sentiment" in df.columns:

        actual = (
            df["airline_sentiment"]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        valid_labels = actual.isin(
            ["positive", "negative", "neutral"]
        )

        y_true = actual[valid_labels]

        y_pred = df.loc[
            valid_labels,
            "predicted_sentiment"
        ]

        report = classification_report(
            y_true,
            y_pred,
            labels=["positive", "neutral", "negative"],
            zero_division=0
        )

        accuracy = accuracy_score(
            y_true,
            y_pred
        )

        matrix = confusion_matrix(
            y_true,
            y_pred,
            labels=["positive", "neutral", "negative"]
        )

        with open(
            OUTPUT_DIR / "classification_report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write("MODEL EVALUATION\n")
            file.write("=" * 40 + "\n")
            file.write(f"Accuracy: {accuracy:.4f}\n\n")
            file.write(report)
            file.write("\n\nConfusion Matrix:\n")
            file.write(str(matrix))

        print("\nMODEL ACCURACY:", round(accuracy * 100, 2), "%")

    else:
        print("\nOriginal sentiment labels not found.")
        print("Classification evaluation skipped.")

    # Save analyzed data
    df.to_csv(
        OUTPUT_DIR / "analyzed_tweets.csv",
        index=False
    )

    # Create visualizations
    print("\nGenerating visualizations...")

    create_visualizations(
        df,
        OUTPUT_DIR
    )

    # Business insights
    total = len(df)

    positive = (
        df["predicted_sentiment"] == "positive"
    ).sum()

    negative = (
        df["predicted_sentiment"] == "negative"
    ).sum()

    neutral = (
        df["predicted_sentiment"] == "neutral"
    ).sum()

    insights = f"""
TASK 4: SENTIMENT ANALYSIS REPORT
================================

Total Tweets Analyzed: {total}

Positive Tweets: {positive}
Negative Tweets: {negative}
Neutral Tweets: {neutral}

Positive Percentage: {positive / total * 100:.2f}%
Negative Percentage: {negative / total * 100:.2f}%
Neutral Percentage: {neutral / total * 100:.2f}%

BUSINESS RECOMMENDATIONS
------------------------

1. Investigate recurring negative customer feedback.

2. Identify positive customer experiences and
   use them to improve marketing strategies.

3. Analyze neutral tweets to understand customer
   questions and information requirements.

4. Compare sentiment percentages across airlines
   to identify areas requiring attention.

5. Use emotion detection to understand common
   emotional signals in customer feedback.

LIMITATIONS
-----------

Lexicon-based analysis may not understand sarcasm,
context, slang or every domain-specific expression.

Emotion detection represents word matches and does
not prove a person's actual emotional state.

The dataset contains historical tweets from 2015.
"""

    with open(
        OUTPUT_DIR / "business_insights.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(insights)

    print("\nBusiness insights report generated!")

    print("\n" + "=" * 60)
    print("TASK 4 COMPLETED SUCCESSFULLY!")
    print("=" * 60)

    print("All results saved in:", OUTPUT_DIR)


if __name__ == "__main__":
    main()
