# Scholarship Eligibility System

# Scholarship Eligibility System

percentage = float(input("Enter your percentage: "))
family_income = float(input("Enter your family annual income: "))

if percentage >= 90 and family_income <= 300000:
    print("Congratulations! You are eligible for a Full Scholarship.")
elif percentage >= 75 and family_income <= 500000:
    print("Congratulations! You are eligible for a Partial Scholarship.")
elif percentage >= 60:
    print("You are eligible for a Merit Certificate but not a scholarship.")
else:
    print("Sorry, you are not eligible for any scholarship.")