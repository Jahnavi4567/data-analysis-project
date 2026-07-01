import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV
df = pd.read_csv("data.csv")

print("Dataset:")
print(df)

# Average
print("\nAverage Marks:")
print(df[['Math','Science','English']].mean())

# Maximum
print("\nMaximum Marks:")
print(df[['Math','Science','English']].max())

# Minimum
print("\nMinimum Marks:")
print(df[['Math','Science','English']].min())

# -------------------------
# Bar Chart
# -------------------------
avg = df[['Math','Science','English']].mean()

plt.figure(figsize=(6,4))
avg.plot(kind='bar')
plt.title("Average Marks")
plt.ylabel("Marks")
plt.savefig("output/bar_chart.png")
plt.show()

# -------------------------
# Scatter Plot
# -------------------------
plt.figure(figsize=(6,4))
plt.scatter(df['Math'], df['Science'])
plt.xlabel("Math")
plt.ylabel("Science")
plt.title("Math vs Science")
plt.savefig("output/scatter_plot.png")
plt.show()

# -------------------------
# Heatmap
# -------------------------
plt.figure(figsize=(6,4))
sns.heatmap(df[['Math','Science','English']].corr(),
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.savefig("output/heatmap.png")
plt.show()