import pandas as pd
import re

# Read comments
comments = pd.read_csv("data/comments_from_api.csv")

# Keep only the important columns
comments = comments[["commentId", "text"]]

# Remove empty comments
comments = comments.dropna(subset=["text"])

# Remove duplicate comments
comments = comments.drop_duplicates(subset=["commentId"])

# Clean comment text
def clean_text(text):
    text = str(text)
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

comments["text"] = comments["text"].apply(clean_text)

# Remove empty text
comments = comments[comments["text"] != ""]

# Save cleaned data
comments.to_csv(
    "outputs/cleaned_comments.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Cleaning completed!")
print("Total comments after cleaning:", len(comments))
from transformers import pipeline

# Read cleaned comments
comments = pd.read_csv("outputs/cleaned_comments.csv")

# Load Arabic sentiment model
sentiment_model = pipeline(
    "text-classification",
    model="AbdelrahmanAkl/arabic-sentiment-compass-arabert"
)

# Analyze comments
texts = comments["text"].fillna("").astype(str).tolist()

predictions = sentiment_model(
    texts,
    batch_size=8,
    truncation=True,
    max_length=128
)

# Store results
results = pd.DataFrame({
    "comment_id": comments["commentId"],
    "text": texts,
    "sentiment": [p["label"] for p in predictions],
    "sentiment_score": [p["score"] for p in predictions],
    "entities": ["[]"] * len(texts)
})

# Save results
results.to_csv(
    "outputs/text_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Sentiment analysis completed!")
print(results["sentiment"].value_counts())
# Named Entity Recognition (NER)

from transformers import pipeline

# Load Arabic NER model
ner_model = pipeline(
    "token-classification",
    model="hatmimoha/arabic-ner",
    aggregation_strategy="simple"
)

# Extract entities from comments
all_entities = []

for comment_id, text in zip(comments["commentId"], texts):
    detected = ner_model(text)

    for entity in detected:
        all_entities.append({
            "comment_id": comment_id,
            "entity": entity["word"],
            "entity_type": entity["entity_group"],
            "score": entity["score"]
        })

# Save detected entities
entities_df = pd.DataFrame(all_entities)
entities_df.to_csv(
    "outputs/ner_entities.csv",
    index=False,
    encoding="utf-8-sig"
)

print("NER completed!")
print("Total entities detected:", len(entities_df))