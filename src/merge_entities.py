import pandas as pd
import json

# Read the results
results = pd.read_csv("outputs/text_results.csv")
entities = pd.read_csv("outputs/ner_entities.csv")

# Match comment IDs
results["comment_id"] = results["comment_id"].astype(str)
entities["comment_id"] = entities["comment_id"].astype(str)

# Group entities by comment
entity_groups = {}

for _, row in entities.iterrows():
    comment_id = row["comment_id"]

    entity = {
        "entity": row["entity"],
        "entity_type": row["entity_type"],
        "score": float(row["score"])
    }

    entity_groups.setdefault(comment_id, []).append(entity)

# Add entities to each comment
results["entities"] = results["comment_id"].map(
    lambda x: json.dumps(entity_groups.get(x, []), ensure_ascii=False)
)

# Save updated results
results.to_csv(
    "outputs/text_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Entities merged successfully!")
print("Total comments:", len(results))