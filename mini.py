import datetime
from collections import defaultdict

# -----------------------------
# Helper Function
# -----------------------------
def calculate_days_left(exam_date):
    today = datetime.date.today()
    return (exam_date - today).days

# -----------------------------
# Step 1: User Input
# -----------------------------
print("📚 AI Study Planner\n")

num_subjects = int(input("Enter number of subjects: "))
subjects = []

for _ in range(num_subjects):
    name = input("\nSubject name: ")
    exam_input = input("Exam date (YYYY-MM-DD): ")
    difficulty = input("Difficulty (easy/medium/hard): ").lower()
    
    exam_date = datetime.datetime.strptime(exam_input, "%Y-%m-%d").date()
    
    subjects.append({
        "name": name,
        "exam_date": exam_date,
        "difficulty": difficulty
    })

daily_hours = float(input("\nAvailable study hours per day: "))

# -----------------------------
# Step 2: Priority Calculation
# -----------------------------
difficulty_weight = {
    "easy": 1,
    "medium": 1.5,
    "hard": 2
}

for subject in subjects:
    days_left = calculate_days_left(subject["exam_date"])
    subject["days_left"] = days_left
    subject["priority"] = difficulty_weight[subject["difficulty"]] / max(days_left, 1)

# Sort subjects by priority (higher first)
subjects.sort(key=lambda x: x["priority"], reverse=True)

# -----------------------------
# Step 3: Generate Schedule
# -----------------------------
schedule = defaultdict(list)
today = datetime.date.today()
max_days = max(sub["days_left"] for sub in subjects)

for day in range(max_days):
    current_date = today + datetime.timedelta(days=day)
    
    for subject in subjects:
        if current_date < subject["exam_date"]:
            hours = round((subject["priority"] / sum(s["priority"] for s in subjects)) * daily_hours, 2)
            schedule[current_date].append(f"{subject['name']} - {hours} hrs")
        
        # Add revision 2 days before exam
        if current_date == subject["exam_date"] - datetime.timedelta(days=2):
            schedule[current_date].append(f"🔥 Revision for {subject['name']}")

# -----------------------------
# Step 4: Display Schedule
# -----------------------------
print("\n📅 Your Personalized Study Plan:\n")

for date in sorted(schedule.keys()):
    print(f"{date}:")
    for task in schedule[date]:
        print("   -", task)
    print()