import matplotlib
matplotlib.use("TkAgg")
import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns

df = pd.read_csv("students.csv")  


print(df.head()); print(df.shape); df.info()
print(df.columns.tolist())
print("Duplicates:", df.duplicated().sum()); print(df.isnull().sum()); print(df.describe())
df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].median())


plt.figure(figsize=(7,5))
plt.hist(df["Marks"], bins=10, color="skyblue", edgecolor="black")
plt.title("Distribution of Marks"); plt.xlabel("Marks"); plt.ylabel("Number of Students")
plt.show()

plt.figure(figsize=(8,5))
df.groupby("Department")["Marks"].mean().plot(kind="bar", color="orange", edgecolor="black")
plt.title("Average Marks by Department"); plt.xlabel("Department"); plt.ylabel("Average Marks")
plt.xticks(rotation=45); plt.tight_layout()
plt.show()

plt.figure(figsize=(7,5))
plt.scatter(df["StudyHours"], df["Marks"], color="green", alpha=0.6)
plt.title("Study Hours vs Marks"); plt.xlabel("Study Hours"); plt.ylabel("Marks")
plt.show()

plt.figure(figsize=(6,5))
sns.boxplot(y=df["Marks"], color="lightcoral")
plt.title("Box Plot of Marks"); plt.ylabel("Marks")
plt.show()


corr = df.select_dtypes(include=np.number).corr()
print(corr)
plt.figure(figsize=(7,5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Matrix")
plt.show()

print(df.groupby("Department")["Marks"].mean().sort_values(ascending=False))
print(df[["StudyHours", "Attendance", "Marks"]].corr()["Marks"])

Q1, Q3 = df["Marks"].quantile([0.25, 0.75]); IQR = Q3 - Q1
print(df[(df["Marks"] < Q1 - 1.5*IQR) | (df["Marks"] > Q3 + 1.5*IQR)])