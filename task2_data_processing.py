import json
import pandas as pd


def process_data():
    input_file = "raw_data.json"
    output_file = "cleaned_data.csv"

    print("Loading raw data...")
    # 1. Load the raw JSON data created in Task 1
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except FileNotFoundError:
        print(f"Error: {input_file} not found. Run Task 1 first!")
        return

    # 2. Convert JSON list to a Pandas DataFrame
    df = pd.DataFrame(raw_data)

    # 3. Select relevant columns for processing
    desired_columns = ["id", "title", "score", "by", "time"]
    existing_columns = [col for col in desired_columns if col in df.columns]
    df = df[existing_columns]

    # 4. Handle missing values
    if "score" in df.columns:
        df["score"] = df["score"].fillna(0).astype(int)
    if "title" in df.columns:
        df["title"] = df["title"].fillna("Untitled")
    if "by" in df.columns:
        df["by"] = df["by"].fillna("Anonymous")

    # 5. Convert Unix timestamp to readable datetime
    if "time" in df.columns:
        df["created_at"] = pd.to_datetime(df["time"], unit="s")

    # 6. Save the cleaned dataset to CSV format
    df.to_csv(output_file, index=False)
    print(f"Task 2 Complete: Cleaned data saved to {output_file}")


if __name__ == "__main__":
    process_data()
