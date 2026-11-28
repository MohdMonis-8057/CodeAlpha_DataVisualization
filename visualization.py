
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_books_data.csv")

# Graph 1: Book Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Price", bins=10, kde=True)
plt.title("Book Price Distribution")
plt.xlabel("Book Price")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png")
plt.show()
plt.close()

# Graph 2: Book Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution")
plt.xlabel("Rating (1 to 5 Stars)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.show()
plt.close()

# Graph 3: Price vs Rating
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Rating", y="Price")
plt.title("Book Price vs Rating")
plt.xlabel("Rating (1 to 5 Stars)")
plt.ylabel("Book Price")
plt.tight_layout()
plt.savefig("price_vs_rating.png")
plt.show()
plt.close()

# Graph 4: Book Availability
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Availability")
plt.title("Book Availability Distribution")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("availability_distribution.png")
plt.show()
plt.close()

print("All Graphs Saved Successfully!")
