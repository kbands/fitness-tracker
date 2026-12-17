"""Fitness Tracker System mini-application (Option 6)."""


def clean_activity_name(raw_name):
    """Clean and format an activity name string."""
    # Remove leading/trailing spaces and capitalize words cleanly
    return raw_name.strip().title()


def add_activity(
    activities, activity_log, unique_activities, name, calories, steps
):
    """Add a fitness activity record and update tracking collections."""
    clean_name = clean_activity_name(name)

    # Store each workout session as a dictionary
    record = {
        "name": clean_name,
        "calories": calories,
        "steps": steps,
    }

    activities.append(record)
    unique_activities.add(clean_name.lower())
    activity_log.append(
        f"Added: {clean_name} ({calories} kcal, {steps} steps)"
    )


def update_activity(activities, index, new_calories, new_steps):
    """Update calories and steps for an activity at a given list index."""
    if 0 <= index < len(activities):
        # Use dictionary update() to modify existing fields cleanly
        activities[index].update({
            "calories": new_calories,
            "steps": new_steps,
        })
        return True
    return False


def remove_activity(activities, index):
    """Remove and return an activity record at a given list index."""
    if 0 <= index < len(activities):
        return activities.pop(index)
    return None


def get_summary(activities):
    """Return total calories and total steps as a tuple."""
    total_calories = 0
    total_steps = 0

    for item in activities:
        # Use get() for safe dictionary value access
        total_calories += item.get("calories", 0)
        total_steps += item.get("steps", 0)

    # Pack and return multiple summary values as a tuple
    summary = (total_calories, total_steps)
    return summary


def filter_by_name(activities, search_term):
    """Return matching activity dictionaries using string methods."""
    query = search_term.strip().lower()
    # Filter matching records using a list comprehension and string check
    return [
        item for item in activities if query in item.get("name", "").lower()
    ]


def display_activities(activities):
    """Display all logged activities with their index numbers."""
    if not activities:
        print("No activities logged yet.")
        return

    for idx, item in enumerate(activities):
        name = item.get("name", "Unknown")
        calories = item.get("calories", 0)
        steps = item.get("steps", 0)
        print(
            f"[{idx}] {name} - "
            f"Calories: {calories} kcal, Steps: {steps}"
        )


def run_app():
    """Run the interactive Fitness Tracker menu."""
    activities = []
    activity_log = []
    unique_activities = set()

    # Seed sample sessions so indexing and slicing can be tested right away
    add_activity(
        activities, activity_log, unique_activities, " walking ", 150, 2200
    )
    add_activity(
        activities, activity_log, unique_activities, "RUNNING", 320, 4100
    )

    while True:
        print("\n--- Fitness Tracker Menu ---")
        print("1. Add activity")
        print("2. View all activities")
        print("3. View first and last 2 activities (indexing & slicing)")
        print("4. Search activity by name")
        print("5. Update activity by index")
        print("6. Remove activity by index")
        print("7. View total summary (calories, steps)")
        print("8. View unique activity types & log")
        print("9. Exit")

        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            name = input("Enter activity name: ")
            try:
                calories = int(input("Enter calories burned: "))
                steps = int(input("Enter steps taken: "))
                add_activity(
                    activities,
                    activity_log,
                    unique_activities,
                    name,
                    calories,
                    steps,
                )
                print("Activity added.")
            except ValueError:
                print("Please enter whole numbers for calories and steps.")

        elif choice == "2":
            display_activities(activities)

        elif choice == "3":
            if activities:
                # Indexing accesses a single item; slicing extracts a sub-list
                print("First activity:", activities[0])
                print("Latest up to 2 activities:", activities[-2:])
            else:
                print("No activities available.")

        elif choice == "4":
            term = input("Enter activity name to search: ")
            results = filter_by_name(activities, term)
            if results:
                for item in results:
                    print(item)
            else:
                print("No matching activities found.")

        elif choice == "5":
            display_activities(activities)
            try:
                idx = int(input("Enter index to update: "))
                new_cal = int(input("Enter new calories: "))
                new_steps = int(input("Enter new steps: "))
                if update_activity(activities, idx, new_cal, new_steps):
                    print("Activity updated.")
                else:
                    print("Invalid index.")
            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "6":
            display_activities(activities)
            try:
                idx = int(input("Enter index to remove: "))
                removed = remove_activity(activities, idx)
                if removed:
                    print(f"Removed: {removed.get('name', 'Activity')}")
                else:
                    print("Invalid index.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "7":
            # Unpack the returned tuple into two variables
            total_cal, total_steps = get_summary(activities)
            print(
                f"Summary Tuple -> Calories: {total_cal} kcal, "
                f"Steps: {total_steps}"
            )

        elif choice == "8":
            print("Unique activity types (set):", unique_activities)
            print("Activity log (list):", activity_log)

        elif choice == "9":
            print("Exiting Fitness Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Please pick 1-9.")


if __name__ == "__main__":
    run_app()
