# Simple Expert System for Computer Troubleshooting
# This program helps diagnose common computer problems based on user input.
# using a forward chaining approach.
def troubleshoot_computer():
    facts = []
    solutions = []

    problem = input("Describe your computer problem: ").lower()
    facts.append(problem)

    rules = [
        {"if": ["no power"], "then": ["Check power cable connection", "Test power outlet", "Check power supply unit"]},
        {"if": ["computer not turning on", "power button unresponsive"], "then": ["Check power cable connection", "Test power outlet", "Check power supply unit"]},
        {"if": ["no display"], "then": ["Check monitor cable connection", "Ensure monitor is powered on", "Try a different monitor or cable", "Check graphics card"]},
        {"if": ["blank screen"], "then": ["Check monitor cable connection", "Ensure monitor is powered on", "Try a different monitor or cable", "Check graphics card"]},
        {"if": ["slow performance"], "then": ["Close unnecessary programs", "Run a virus scan", "Check disk space", "Consider adding more RAM"]},
        {"if": ["applications freezing"], "then": ["Close unnecessary programs", "Check for software updates", "Consider adding more RAM"]},
        {"if": ["no internet connection"], "then": ["Check network cables", "Restart router/modem", "Check Wi-Fi settings", "Contact ISP"]},
        {"if": ["cannot connect to wi-fi"], "then": ["Restart router/modem", "Check Wi-Fi password", "Update network drivers"]}
    ]

    new_facts = True
    while new_facts:
        new_facts = False
        for rule in rules:
            if all(condition in facts for condition in rule["if"]):
                for step in rule["then"]:
                    if step not in solutions:
                        solutions.append(step)
                        new_facts = True

    if solutions:
        print("\nPossible solutions:")
        for i, s in enumerate(solutions, 1):
            print(f"{i}. {s}")
    else:
        print("\nNo specific solutions found. Try describing the issue differently.")

if __name__ == "__main__":
    troubleshoot_computer()
