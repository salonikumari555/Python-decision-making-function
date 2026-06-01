# Loan Eligibility Checker

age = int(input("Enter your age: "))
income = float(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

if age < 18:
    print("Not Eligible: Applicant must be at least 18 years old.")
elif income < 25000:
    print("Not Eligible: Monthly income should be at least ₹25,000.")
elif credit_score < 650:
    print("Not Eligible: Credit score should be at least 650.")
else:
    print("Congratulations! You are eligible for the loan.")