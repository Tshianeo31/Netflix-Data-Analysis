import pandas as pd
#to load the dataset
df = pd.read_csv("netflix_titles.csv")
#to display first few rows
print(df.head())

#basic information about the dataset
print(df.info())

#to check the null values
print(df.isnull().sum())

#cleaning the data
#dropping the null values
df=df.drop_duplicates()

#fill missing values
df = df.fillna({'country': 'Unknown', 'rating': 'Unknown'})

#total show and movies
print(df['type'].value_counts())

#most common genres
from collections import Counter
genres = ','.join(df['listed_in']).split(',')
genre_count = Counter([g.strip() for g in genres])
print(genre_count.most_common(10))

df['country'].value_counts().head(10).plot(kind='bar', title='Top 10 Countries with Most Shows')

import matplotlib.pyplot as plt

df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

df['year_added'].value_counts().sort_index().plot(kind='line', title='Content Added Over Years')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.show()

import seaborn as sns

plt.figure(figsize=(8,4))
sns.countplot(data=df, x='type', palette='Set2')
plt.title('Movies vs TV Shows')
plt.show()
