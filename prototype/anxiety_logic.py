# Mental Cycle — Anxiety State Prototype
# Used to test branching logic before Ren'Py implementation

def check_ending(anxiety):
    if anxiety >= 70:
        return "Spiral"
    elif anxiety >= 40:
        return "Stagnation"
    else:
        return "First Step"

def simulate_playthrough(choices):
    anxiety = 0
    for choice in choices:
        if choice == "avoid":
            anxiety -= 5
        elif choice == "engage":
            anxiety += 10
        elif choice == "partial":
            anxiety += 5
        anxiety = max(0, min(100, anxiety))
        print(f"Choice: {choice} | Anxiety: {anxiety}")
    print(f"Ending: {check_ending(anxiety)}")

# Test run
simulate_playthrough(["avoid", "partial", "engage", "avoid", "engage"])
