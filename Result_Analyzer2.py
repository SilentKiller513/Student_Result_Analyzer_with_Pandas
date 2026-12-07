import pandas as pd
import matplotlib.pyplot as plt

students = []

while True:
    n = input("Enter number of students:")
    if n.isdigit():
        n = int(n)
        break
    else:
        print("Please enter a valid number!!!")

for i in range(n):
    name = input(f"Enter the name of student {i+1}:")
    while True:
        mark = input(f"Enter the mark of student {i+1}:")
        if mark.isdigit():
            mark = int(mark)
            break
        else:
            print("Please enter a valid mark!!!")

    students.append({"Name":name, "Marks": mark})

df = pd.DataFrame(students)

def get_grades(mark):
    if mark>=90:
        return "A"
    elif mark>=75:
        return "B"
    elif mark>=50:
        return "C"
    else:
        return "F"
    
df["Grade"] = df["Marks"].apply(get_grades)
df.to_csv(r"Student_Result_Analyzer_with_Pandas\students.csv", index=False)

top_student = df.loc[df["Marks"].idxmax()]

passed = len(df[df["Grade"] != "F"])
failed = len(df[df["Grade"] == "F"])

print("\n---Student Data---")
print(df)

print("\nAverage:", df["Marks"].mean())
print("Max:", df["Marks"].max())
print("Min:", df["Marks"].min())
print(f"Top_Student: {top_student["Name"]} ({top_student["Marks"]})")
print("Passed:", passed)
print("Failed:", failed)

df.plot(x="Name", y="Marks", kind="bar")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df["Grade"].value_counts().plot(kind="bar")
plt.title("Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Count")
plt.show()