import json
import requests


def fetch_trending_data():
    # 1. Target URL (Hacker News Top Stories API)
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"

    print("Fetching story IDs...")
    response = requests.get(url)

    # Check if request was successful
    if response.status_code != 200:
        print(f"Failed to fetch data. Status code: {response.status_code}")
        return

    # Extract the top 10 story IDs
    story_ids = response.json()[:10]

    raw_data = []

    print("Fetching story details...")
    # 2. Fetch individual story details for each ID
    for item_id in story_ids:
        item_url = f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json"
        item_response = requests.get(item_url)

        if item_response.status_code == 200:
            raw_data.append(item_response.json())

    # 3. Save fetched raw data into a local JSON file
    output_filename = "raw_data.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(raw_data, f, indent=4)

    print(f"Task 1 Complete: Successfully saved {len(raw_data)} items to {output_filename}")


if __name__ == "__main__":
    fetch_trending_data()
