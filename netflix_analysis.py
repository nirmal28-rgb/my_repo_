import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('data/netflix_titles.csv')

# Show first rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Fill missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Unknown')

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date column
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Create year_added column
df['year_added'] = df['date_added'].dt.year

# Movies vs TV Shows
print(df['type'].value_counts())

# Plot Movies vs TV Shows
sns.countplot(x='type', data=df)
plt.title('Movies vs TV Shows')
plt.show()

# Top Countries
top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title('Top Countries Producing Netflix Content')

plt.show()

# Content added over years
year_data = df['year_added'].value_counts().sort_index()

plt.figure(figsize=(12,5))

sns.lineplot(
    x=year_data.index,
    y=year_data.values
)

plt.title('Netflix Content Added Over Years')

plt.xlabel('Year')
plt.ylabel('Content Count')

plt.show()

# Save cleaned data
df.to_csv('data/netflix_cleaned.csv', index=False)

print("Cleaned dataset saved successfully!")