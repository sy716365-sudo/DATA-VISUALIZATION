import pandas as pd
import matplotlib.pyplot as plt

# CSV file read karo
df = pd.read_csv("books.csv")

# Price ko number me convert karo
df["Price"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)
# Top 10 books
top10 = df.head(10)

# Bar Chart
plt.figure(figsize=(10, 5))
plt.bar(top10["Book Name"], top10["Price"])

plt.title("Top 10 Book Prices")
plt.xlabel("Book Name")
plt.ylabel("Price")

plt.xticks(rotation=90)
plt.tight_layout()

# Image save karo
plt.savefig("book_prices.png")

# Graph show karo
plt.show()

print("Visualization completed successfully.")