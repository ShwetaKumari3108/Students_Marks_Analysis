import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data/Student.csv")

# Remove extra spaces from column names
data.columns = data.columns.str.strip()

# Calculate Total and Average
data["Total"] = data[["Maths", "Physics", "Chemistry"]].sum(axis=1)
data["Average"] = data["Total"] / 3

# Assign Grades
def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

data["Grade"] = data["Average"].apply(assign_grade)

print("Student Performance:\n")
print(data)

print("\nTop Scorer:")
print(data.loc[data["Total"].idxmax()])

# Plot Average Marks
plt.bar(data.index, data["Average"])
plt.xlabel("Student Index")
plt.ylabel("Average Marks")
plt.title("Student Average Marks")
plt.show()
