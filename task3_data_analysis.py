import pandas as pd


def analyze_data():
    input_file = "cleaned_data.csv"

    print("Loading cleaned data...")
    # 1. Load the cleaned CSV data from Task 2
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: {input_file} not found. Run Task 2 first!")
        return

    # 2. Perform statistical calculations
    total_records = len(df)
    avg_score = df["score"].mean() if "score" in df.columns else 0
    max_score = df["score"].max() if "score" in df.columns else 0
    min_score = df["score"].min() if "score" in df.columns else 0

    # 3. Find top-performing item
    if "score" in df.columns and "title" in df.columns:
        top_item_idx = df["score"].idxmax()
        top_title = df.loc[top_item_idx, "title"]
        top_author = df.loc[top_item_idx, "by"]
    else:
        top_title, top_author = "N/A", "N/A"

    # 4. Display findings
    print("\n================ DATA ANALYSIS REPORT ================")
    print(f"Total Trending Items Analyzed : {total_records}")
    print(f"Average Engagement Score       : {avg_score:.2f}")
    print(f"Highest Score                  : {max_score}")
    print(f"Lowest Score                   : {min_score}")
    print("------------------------------------------------------")
    print(f"Top Trending Item              : '{top_title}'")
    print(f"Submitted By                   : {top_author}")
    print("======================================================\n")

    print("Task 3 Complete: Data analysis executed successfully.")


if __name__ == "__main__":
    analyze_data()
