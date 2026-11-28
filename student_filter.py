import pandas as pd

n = int(input())
records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append((name, float(marks), float(attendance)))

df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True])

if eligible.empty:
    print("No Eligible Students")
else:
    fmt = lambda x: f"{x:g}"
    print(eligible.to_string(index=False, formatters={"Marks": fmt, "Attendance": fmt}))
    print("Total Eligible:", len(eligible))
