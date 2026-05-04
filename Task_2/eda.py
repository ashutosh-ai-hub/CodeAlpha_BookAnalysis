import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "books_data.csv")

df = pd.read_csv(csv_path)
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df["Price"] = df["Price"].str.replace("Â£", "").astype(float)
rating_map = {
    "One":1, "Two":2, "Three":3, "Four":4, "Five":5
}

df["Rating"] = df["Rating"].map(rating_map)
print(df.head())
print("Average Price:", df["Price"].mean())
print(df["Rating"].value_counts())
print(df[df["Price"] == df["Price"].max()])
plt.hist(df["Price"], bins=10)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.savefig("price_distribution.png")
plt.show()

sns.countplot(x="Rating", data=df)
plt.title("Rating Distribution")
plt.savefig("rating_distribution.png")
plt.show()

sns.boxplot(x="Rating", y="Price", data=df)
plt.title("Price vs Rating")
plt.savefig("price_vs_rating.png")
plt.show()