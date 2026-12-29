import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Read the results
results = pd.read_csv("outputs/text_results.csv")
entities = pd.read_csv("outputs/ner_entities.csv")

# 1. Sentiment Distribution
sentiment_counts = results["sentiment"].value_counts()

plt.figure(figsize=(8, 5))
sentiment_counts.plot(kind="bar")
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Comments")
plt.tight_layout()
plt.savefig("outputs/sentiment_distribution.png")
plt.close()

# Normalize entity types
def normalize_type(entity_type):
    entity_type = str(entity_type).upper()
    entity_type = entity_type.replace("B-", "").replace("I-", "")

    if entity_type in ["PER", "PERSON"]:
        return "PER"
    elif entity_type in ["LOC", "LOCATION", "GPE"]:
        return "LOC"
    elif entity_type in ["ORG", "ORGANIZATION"]:
        return "ORG"
    return entity_type

entities["entity_type"] = entities["entity_type"].apply(normalize_type)

# 2. Top 10 Entities for each type
for entity_type in ["PER", "LOC", "ORG"]:

    selected = entities[entities["entity_type"] == entity_type]

    top_entities = selected["entity"].value_counts().head(10)

    if not top_entities.empty:
        plt.figure(figsize=(10, 6))
        top_entities.sort_values().plot(kind="barh")

        plt.title("Top 10 " + entity_type + " Entities")
        plt.xlabel("Frequency")
        plt.ylabel("Entity")

        plt.tight_layout()
        plt.savefig("outputs/top_10_" + entity_type + ".png")
        plt.close()

print("Visualizations completed!")
print("Charts saved in the outputs folder.")