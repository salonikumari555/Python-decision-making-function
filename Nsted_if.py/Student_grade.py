#  Student grade classification
grade = int(input("Enter the grade: "))
if grade >= 90: 
    print("Grade: A++")
elif grade >= 80:
    print("Grade: A")
elif grade >= 70:
    print("Grade: B")
elif grade >= 60:
    print("Grade: C")
elif grade >= 50:
    print("Grade: D")
else:
    print("Grade: F")