import random
from constraint import Problem, AllDifferentConstraint

def create_ipl_schedule():
    teams = ['CSK', 'MI', 'RCB', 'KKR']
    matches = [f"{teams[i]}_vs_{teams[j]}" for i in range(len(teams)) for j in range(i + 1, len(teams))]
    days = list(range(1, len(matches) + 1))

    problem = Problem()
    for match in matches:
        problem.addVariable(match, days)

    problem.addConstraint(AllDifferentConstraint(), matches)

    def valid_schedule(*days_assigned):
        schedule = {}
        for i, match in enumerate(matches):
            day = days_assigned[i]
            if day not in schedule:
                schedule[day] = set()
            t1, t2 = match.split('_vs_')
            if t1 in schedule[day] or t2 in schedule[day]:
                return False
            schedule[day].update([t1, t2])
        return True

    problem.addConstraint(valid_schedule, matches)
    solutions = problem.getSolutions()

    if not solutions:
        print("No schedule found.")
        return

    print(f"Total schedules found: {len(solutions)}")
    choice = input(f"Which schedule do you want to see? (1-{len(solutions)}): ").strip()

    try:
        choice = int(choice)
        if 1 <= choice <= len(solutions):
            print(f"\nSchedule {choice}\n")
            show_schedule(solutions[choice - 1])
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")

def show_schedule(solution):
    time_slots = ["3:30 PM", "7:30 PM"]
    daily = {}
    for match, day in solution.items():
        daily.setdefault(day, []).append(match)

    for day in sorted(daily.keys()):
        print(f"Day {day}:")
        used_slots = []
        for match in daily[day]:
            t1, t2 = match.split('_vs_')
            available_slots = [slot for slot in time_slots if slot not in used_slots]
            slot = random.choice(available_slots) if available_slots else random.choice(time_slots)
            used_slots.append(slot)
            print(f"   {t1} vs {t2} at {slot}")
        print()

if __name__ == "__main__":
    create_ipl_schedule()
