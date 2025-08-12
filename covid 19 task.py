import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams['figure.dpi'] = 110

path = '/users/khale/downloads/country_wise_latest.csv'
df = pd.read_csv(path)

df_clean = df.dropna(subset=['Confirmed', 'Deaths', 'Confirmed last week'])
df_clean = df_clean.copy()
df_clean['Confirmed_pos'] = df_clean['Confirmed'].clip(lower=1)
df_clean['Deaths_pos'] = df_clean['Deaths'].clip(lower=1)

# Bar chart - Top 10 confirmed
top10_confirmed = df_clean.nlargest(10, 'Confirmed')
plt.figure(figsize=(10, 6))
sns.barplot(data=top10_confirmed, x='Confirmed', y='Country/Region', palette='viridis')
plt.title('Top 10 Countries by Confirmed Cases')
plt.xlabel('Confirmed Cases')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# Scatter plot - Confirmed vs Deaths
scatter_df = df_clean[(df_clean['Confirmed_pos'] > 0) & (df_clean['Deaths_pos'] > 0)].copy()
plt.figure(figsize=(8, 6))
sns.scatterplot(data=scatter_df, x='Confirmed_pos', y='Deaths_pos', hue='WHO Region', size='Deaths', sizes=(20, 200), alpha=0.7, edgecolor='k')
plt.xscale('log')
plt.yscale('log')
plt.title('Confirmed Cases vs Deaths (log-log)')
plt.xlabel('Confirmed (log scale)')
plt.ylabel('Deaths (log scale)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()


# Box plot - Deaths by WHO Region
plt.figure(figsize=(10, 6))
box_df = df_clean[df_clean['Deaths_pos'] > 0].copy()
sns.boxplot(data=box_df, x='WHO Region', y='Deaths_pos', palette='Set2')
plt.yscale('log')
plt.title('Distribution of Deaths by WHO Region (log scale)')
plt.xlabel('WHO Region')
plt.ylabel('Deaths (log scale)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# Pie chart - Top 5 confirmed share
top5 = df_clean.nlargest(5, 'Confirmed').copy()
plt.figure(figsize=(7, 7))
plt.pie(top5['Confirmed'], labels=top5['Country/Region'], autopct='%1.1f%%', startangle=140, explode=[0.05]*5)
plt.title('Share of Confirmed Cases among Top 5 Countries')
plt.tight_layout()
plt.show()
