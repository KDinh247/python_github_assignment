#Welcome Message
print("Welcome to my Python program!")

#Ask User for Input
hours = input("How many hours did you sleep today?")

#Convert Input and Perform a Calculation
hours = float(hours)
weekly_hours = hours*7

#Display the Result Clearly
print(f"You are on track to study {weekly_hours} hours this week.")

#Add Simple Error Handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.") 
    exit()   