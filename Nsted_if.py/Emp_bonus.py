#  Determine employee bonus eligibility
employee_name = input("Enter employee name: ")
years_of_service = int(input("Enter years of service: ")) 
      
if years_of_service >= 5:
    print(f"{employee_name} is eligible for a bonus.")  