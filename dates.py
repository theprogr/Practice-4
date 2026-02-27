from datetime import datetime, timedelta


# 1. Creating Date Object
now = datetime.now()
print("Current date and time:", now)



# 2. Creating Specific Date
specific_date = datetime(2025, 1, 1)
print("Specific date:", specific_date)


# 3. Date Formatting
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date:", formatted)



# 4. Calculating Time Difference
future = datetime(2026, 1, 1)
difference = future - now
print("Days until 2026:", difference.days)


