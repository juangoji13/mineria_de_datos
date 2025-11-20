
# Google Colab - Analysis instructions (

## 1) Mount Drive and upload dataset
from google.colab import files
uploaded = files.upload()  # upload university_student_data.csv

## 2) Imports
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
%matplotlib inline

## 3) Load dataset
df = pd.read_csv('university_student_data.csv')
df.head()

## 4) Describe columns and basic info
df.info()
df.describe(include='all')

## 5) Retention rate trends over time
# Ensure 'retention_rate' and 'year' columns exist; if retention is a percentage string, convert to numeric.
df['year'] = df['year'].astype(int)
if df['retention_rate'].dtype == 'object':
    df['retention_rate'] = df['retention_rate'].str.replace('%','').astype(float)
retention = df.groupby('year')['retention_rate'].mean().reset_index()
plt.figure(figsize=(10,4))
sns.lineplot(data=retention, x='year', y='retention_rate', marker='o')
plt.title('Average Retention Rate by Year')
plt.show()

## 6) Satisfaction scores by year
sat = df.groupby('year')['satisfaction_score'].mean().reset_index()
plt.figure(figsize=(10,4))
sns.barplot(data=sat, x='year', y='satisfaction_score')
plt.title('Average Satisfaction Score by Year')
plt.show()

## 7) Comparison between Spring and Fall
if 'term' in df.columns:
    comp = df.groupby(['year','term'])['enrolled'].sum().reset_index()
    plt.figure(figsize=(12,5))
    sns.barplot(data=comp, x='year', y='enrolled', hue='term')
    plt.title('Enrolled: Spring vs Fall by Year')
    plt.show()
