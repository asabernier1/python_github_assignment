print("Welcome to my Python program!")
hours = input("How many hours did you study today?")
hours = float(hours)
weekly_hours = hours * 7
print("If you study", hours, "hours a day, you will study", weekly_hours, "hours in a week.")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number for hours.")
    exit()
    
