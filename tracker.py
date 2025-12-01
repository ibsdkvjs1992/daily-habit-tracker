import json
from datetime import date

with open("habits.json", "r") as f:
    habits = json.load(f)

print("Your habits:")
for i, h in enumerate(habits.keys(), 1):
    print(f"{i}. {h}")

choice = int(input("Select habit number: ")) - 1
habit_name = list(habits.keys())[choice]

today = str(date.today())
if today not in habits[habit_name]:
    habits[habit_name].append(today)
    print(f"Marked {habit_name} for today!")
else:
    print(f"{habit_name} already marked today.")

with open("habits.json", "w") as f:
    json.dump(habits, f, indent=2)

streak = len(habits[habit_name])
print(f"Current streak for {habit_name}: {streak} days")
