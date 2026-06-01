# Check eligibility for college admission based on marks and age
marks=int(input("enter your marks:"))
age=int(input("enter your age:"))
if marks>=60 and age>18:
    print("congrats! you are eligible for college admission")
else:
    print("sorry! you are not eligible for college admission")