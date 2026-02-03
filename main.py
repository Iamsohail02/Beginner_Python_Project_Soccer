# STEP 1: Import libraries
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# STEP 2: Load dataset
print("Files inside data folder:", os.listdir("data"))
data_path = "data/EPL_2018_2019.csv"
df = pd.read_csv(data_path)

# STEP 3: Display first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# STEP 4: Dataset information
print("\nDataset Info:")
print(df.info())

# STEP 5: Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# STEP 6: Create Total Goals column
df['TotalGoals'] = df['FTHG'] + df['FTAG']

# STEP 7: Basic statistics
print("\nAverage goals per match:", df['TotalGoals'].mean())
print("Maximum goals in a match:", df['TotalGoals'].max())

# STEP 8: Match results count
print("\nMatch Results Count:")
print(df['FTR'].value_counts())

# STEP 9: Visualization – Goals Distribution
plt.figure()
sns.histplot(df['TotalGoals'], bins=8)
plt.title("Goals Per Match Distribution")
plt.xlabel("Goals")
plt.ylabel("Number of Matches")
plt.show()

# STEP 10: Home goals by team
home_goals = df.groupby('HomeTeam')['FTHG'].sum().sort_values(ascending=False)

plt.figure()
home_goals.head(10).plot(kind='bar')
plt.title("Top 10 Teams by Home Goals")
plt.xlabel("Team")
plt.ylabel("Goals")
plt.show()

# STEP 11: Away goals by team
away_goals = df.groupby('AwayTeam')['FTAG'].sum().sort_values(ascending=False)

plt.figure()
away_goals.head(10).plot(kind='bar', color='orange')
plt.title("Top 10 Teams by Away Goals")
plt.xlabel("Team")
plt.ylabel("Goals")
plt.show()

print("\nAnalysis Completed Successfully!")
