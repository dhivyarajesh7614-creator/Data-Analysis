# Task 4 – Sentiment Analysis

## 📌 Project Overview

This project focuses on analyzing textual data using Natural Language Processing (NLP) techniques to identify sentiment and emotional patterns in customer feedback.

The project uses an airline tweets dataset to classify tweets into three sentiment categories: **Positive, Negative, and Neutral**. It also performs emotion detection, analyzes sentiment patterns across different airlines, generates visualizations, and produces business insights.

The objective is to understand public opinion, identify customer satisfaction patterns, and generate useful insights that can support business decision-making.

## 🎯 Objectives

- Analyze text data and classify it as positive, negative, or neutral.
- Apply text preprocessing techniques to clean textual data.
- Perform sentiment analysis using lexicon-based analysis.
- Detect emotions expressed in customer feedback.
- Analyze sentiment distribution across different airlines.
- Evaluate sentiment classification using accuracy, classification report, and confusion matrix.
- Visualize sentiment and emotion patterns.
- Generate business insights and recommendations based on the analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data loading, preprocessing, and analysis |
| Scikit-learn | Classification evaluation metrics |
| NLP | Text preprocessing and sentiment analysis |
| Matplotlib / Seaborn | Data visualization (as used in the visualization module) |
| CSV | Dataset handling and result storage |

## 📂 Project Structure

```text
Task4_Sentiment_Analysis/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── raw/
│       └── Tweets.csv
│
├── src/
│   ├── __init__.py
│   ├── run_analysis.py
│   ├── sentiment_analyzer.py
│   └── visualizations.py
│
└── outputs/
    ├── airline_sentiment.png
    ├── airline_sentiment_percentage.png
    ├── emotion_distribution.png
    ├── sentiment_distribution.png
    │
    ├── airline_sentiment_summary.csv
    ├── analyzed_tweets.csv
    ├── emotion_summary.csv
    └── sentiment_summary.csv
    │
    ├── business_insights.txt
    └── classification_report.txt
```

## 📊 Dataset

**Dataset:** Tweets.csv

The project uses an airline tweets dataset containing customer opinions and feedback about different airlines.

The dataset is stored in:

```text
data/raw/Tweets.csv
```

The analysis requires a `text` column containing tweet content.

The following additional columns are used when available:

- `airline` – Identifies the airline associated with the tweet.
- `airline_sentiment` – Contains the original sentiment labels used for evaluating the predicted sentiment.

## ⚙️ Project Workflow

### 1. Data Loading

- Loads the Tweets.csv dataset using Pandas.
- Checks whether the dataset exists.
- Validates the presence of the required `text` column.
- Displays the total number of records.

### 2. Text Preprocessing

- Removes records with missing text.
- Applies the `clean_text()` function to preprocess tweet content.
- Stores the processed text in a new column named `cleaned_text`.

### 3. Sentiment Analysis

- Analyzes the cleaned text.
- Classifies each tweet into one of three categories:
  - Positive
  - Neutral
  - Negative
- Stores the predicted sentiment in the dataset.

### 4. Emotion Detection

- Applies emotion detection to the cleaned tweets.
- Identifies emotional patterns using the implemented emotion detection function.
- Stores the detected emotion results for further analysis.

### 5. Sentiment Analysis and Summary

- Calculates the total number of positive, neutral, and negative tweets.
- Computes the percentage distribution of each sentiment.
- Generates an overall sentiment summary.
- Performs airline-wise sentiment analysis when airline information is available.

### 6. Model Evaluation

When the original `airline_sentiment` column is available, the project compares the predicted sentiment with the original sentiment labels.

The evaluation includes:

- **Accuracy Score:** Measures the proportion of correctly classified tweets.
- **Classification Report:** Provides precision, recall, and F1-score.
- **Confusion Matrix:** Shows the comparison between actual and predicted sentiment categories.

The evaluation results are saved in `classification_report.txt`.

### 7. Data Visualization

Generates visual representations to understand sentiment and emotion patterns.

The visualizations include:

- Overall sentiment distribution.
- Airline-wise sentiment analysis.
- Airline sentiment percentage.
- Emotion distribution.

### 8. Business Insights

Generates a business insights report containing:

- Total tweets analyzed.
- Positive, negative, and neutral tweet counts.
- Sentiment percentages.
- Business recommendations.
- Limitations of the analysis.

## 📈 Project Outputs

All generated results are saved in the `outputs/` directory.

### Visualizations

| Output File | Description |
|---|---|
| `sentiment_distribution.png` | Displays the overall distribution of positive, neutral, and negative tweets. |
| `airline_sentiment.png` | Visualizes sentiment distribution across airlines. |
| `airline_sentiment_percentage.png` | Shows airline-wise sentiment percentages. |
| `emotion_distribution.png` | Displays the distribution of detected emotions. |

### CSV Reports

| Output File | Description |
|---|---|
| `analyzed_tweets.csv` | Contains the original data along with cleaned text, predicted sentiment, and emotion results. |
| `sentiment_summary.csv` | Contains sentiment counts and percentages. |
| `airline_sentiment_summary.csv` | Contains airline-wise sentiment counts. |
| `emotion_summary.csv` | Contains the count of detected emotions. |

### Text Reports

| Output File | Description |
|---|---|
| `classification_report.txt` | Contains accuracy, precision, recall, F1-score, and confusion matrix when original labels are available. |
| `business_insights.txt` | Contains sentiment statistics, business recommendations, and analysis limitations. |

## 💡 Business Insights and Applications

The results of sentiment analysis can help businesses:

1. Identify recurring negative customer feedback and areas that require improvement.
2. Understand positive customer experiences and use them to improve marketing strategies.
3. Analyze neutral feedback to understand customer questions and information requirements.
4. Compare sentiment patterns across airlines to identify areas requiring attention.
5. Understand common emotional signals in customer feedback.

## ⚠️ Limitations

- Lexicon-based sentiment analysis may not fully understand sarcasm, context, slang, or domain-specific expressions.
- Emotion detection is based on word matches and does not necessarily represent a person's actual emotional state.
- The dataset contains historical tweets from 2015.
- Classification evaluation is performed only when the original sentiment labels are available.

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Task4_Sentiment_Analysis
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Project

```bash
python -m src.run_analysis
```

After successful execution, the generated visualizations, CSV summaries, classification report, and business insights will be available in the `outputs/` directory.

## 🏁 Conclusion

This project demonstrates the application of Natural Language Processing and sentiment analysis to real-world textual data.

By combining text preprocessing, sentiment classification, emotion detection, evaluation metrics, and data visualization, the project transforms raw customer feedback into meaningful information.

The generated reports and visualizations help understand customer opinions, identify sentiment patterns, and support data-driven business decisions.

---

**Internship:** CodeAlpha – Data Analytics Internship  
**Task:** Task 4 – Sentiment Analysis