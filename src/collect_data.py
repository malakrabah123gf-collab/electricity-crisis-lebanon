import os
import csv
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

API_TOKEN = os.getenv("APIFY_TOKEN")

if not API_TOKEN:
    raise ValueError("APIFY_TOKEN not found in .env file")

client = ApifyClient(API_TOKEN)

video_urls = [
    "https://youtu.be/ygVFTUETCHA",
    "https://youtu.be/FllR55P9AbU",
    "https://youtu.be/v93jvsEBPSw",
    "https://youtu.be/TeJeBq-Grwc",
    "https://youtu.be/CNTxV38Iquc",
    "https://youtu.be/xhpxa-5eibg",
    "https://youtu.be/27a9mbxBvdc",
    "https://youtu.be/eNq2GFOSPR0",
    "https://youtu.be/oivbzP42QrQ",
    "https://youtu.be/N24AMVkE3NE"
]

run_input = {
    "startUrls": video_urls,
    "sortBy": "top",
    "includeReplies": False,
    "maxResults": 0,
    "includeVideoInfo": False
}

print("Starting Apify...")

run = client.actor("solidcode/youtube-comments-scraper").call(
    run_input=run_input
)

items = client.dataset(run.default_dataset_id).iterate_items()

comments = []

for item in items:
    text = item.get("text") or item.get("comment") or item.get("commentText")
    comment_id = item.get("commentId") or item.get("id") or item.get("cid")

    if text:
        comments.append({
            "commentId": comment_id,
            "text": text
        })

os.makedirs("data", exist_ok=True)

with open("data/comments_from_api.csv", "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["commentId", "text"])
    writer.writeheader()
    writer.writerows(comments)

print("Finished!")
print("Total comments collected:", len(comments))