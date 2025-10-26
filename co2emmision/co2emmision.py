import pandas as pd
import seaborn as sns
df = pd.read_csv("co2_emissions.csv")
df = df.dropna(subset=['value'])
df.rename(columns={
    'country_name': 'country',
    'value': 'co2_emissions'
}, inplace=True)
sns.histplot(df['co2_emissions'], bins=30, kde=True, color='skyblue')
sns.despine()
sns.set_style("whitegrid")
import matplotlib.pyplot as plt
plt.title("Distribution of CO2 Emissions per Capita")
plt.xlabel("CO2 Emissions (metric tons per capita)")
plt.ylabel("Frequency")
plt.show()
global_trend = df.groupby('year')['co2_emissions'].mean().reset_index()
sns.relplot(
    x='year', 
    y='co2_emissions', 
    kind='line', 
    data=global_trend, 
    marker='o', 
    height=5, 
    aspect=2
)
plt.title("Global Average CO2 Emissions Over Time")
plt.xlabel("Year")
plt.ylabel("Average CO2 Emissions")
plt.show()
top10 = df.groupby('country')['co2_emissions'].mean().sort_values(ascending=False).head(10).reset_index()

sns.barplot(
    x='co2_emissions', 
    y='country', 
    data=top10, 
    palette='viridis'
)
plt.title("Top 10 Countries by Average CO2 Emissions")
plt.xlabel("Average CO2 Emissions (metric tons per capita)")
plt.ylabel("Country")
plt.show()
