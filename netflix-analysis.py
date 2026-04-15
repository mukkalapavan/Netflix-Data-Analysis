import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("netflix.csv")

# Show data
print("First 5 rows:\n", df.head())

# Clean column names
df.columns = df.columns.str.lower().str.replace(' ', '_')

# Handle missing values
df = df.dropna(subset=['type', 'release_year'])

# Movies vs TV Shows
type_count = df['type'].value_counts()

print("\nContent Type Count:\n", type_count)

# Plot Movies vs TV Shows
plt.figure()
type_count.plot(kind='bar')
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# Content released per year
year_count = df['release_year'].value_counts().sort_index()

print("\nContent Release Trend:\n", year_count.tail())

# Plot yearly trend
plt.figure()
year_count.plot()
plt.title("Content Release Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Shows")
plt.show()

# Top countries
top_countries = df['country'].value_counts().head(10)

print("\nTop Countries:\n", top_countries)

# Plot top countries
plt.figure()
top_countries.plot(kind='bar')
plt.title("Top 10 Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()