import numpy as np, pandas as pd

np.random.seed(42)
n = 120
dept = np.random.choice(["CSE", "ECE", "MECH", "CIVIL", "EEE"], n)
study = np.round(np.random.uniform(1, 8, n), 1)
att = np.round(np.random.uniform(60, 100, n), 1)
marks = np.round(25 + study * 5 + (att - 60) * 0.4 + np.random.normal(0, 6, n), 1).clip(0, 100)

df = pd.DataFrame({"StudentID": range(1, n + 1), "Department": dept,
                   "StudyHours": study, "Attendance": att, "Marks": marks})

df.loc[5, "Marks"] = np.nan      # missing value
df.loc[10, "Marks"] = 5          # outlier
df = pd.concat([df, df.iloc[[3]]], ignore_index=True)   # duplicate row

df.to_csv("students.csv", index=False)
print("students.csv created")