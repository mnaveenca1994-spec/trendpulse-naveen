import matplotlib.pyplot as plt
import pandas as pd


def visualize_data():
    df = pd.read_csv("cleaned_data.csv")

    plt.figure(figsize=(10, 5))
    plt.barh(df["title"].str[:30], df["score"], color="skyblue")
    plt.xlabel("Score")
    plt.ylabel("Story Title")
    plt.title("Trending Items Score Comparison")
    plt.tight_layout()

    plt.savefig("trending_visualization.png")
    print("Task 4 Complete: Visualization created and saved.")


if __name__ == "__main__":
    visualize_data()
