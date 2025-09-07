def main():
    exercise_list = []
    print("Welcome to Workout Tracker Lite!")

    def add_exercise():
        while True:
            name = input("Enter exercise name: ").strip()
            if not name:
                print("Name required. Canceled.")
                return

            sets_str = input("Enter sets: ").strip()
            reps_str = input("Enter reps: ").strip()
            if not sets_str.isdigit() or not reps_str.isdigit():
                print("Sets/reps must be positive numbers. Canceled.")
                return
            sets = int(sets_str)
            reps = int(reps_str)

            exercise_list.append((name, sets, reps))
            print("Exercise added!")
            while True:
                add_another = input("Add another? (y/n): ").strip().lower()
                if add_another == "y":
                    print()
                    break
                elif add_another == "n":
                    return
                else:
                    print("Invalid input, try again.")
                    continue

    def view_workout():
        if not exercise_list:
            print("No exercises have been added yet!")
            return
        else:
            print("Today's workout")
            for exercise in exercise_list:
                name, sets, reps = exercise
                print(f"- {name}: {sets} sets of {reps} reps")

    while True:
        command = input(
            f"\nChoose an option: \n 1. Add exercise \n 2. View workout \n 3. Quit \n > ")
        if command.lower() in ("1", "add exercise", "a"):
            print("\n> 1.")
            add_exercise()

        elif command.lower() in ("2", "view workout", "v"):
            print("\n> 2.")
            view_workout()

        elif command in ("3", "q", "quit"):
            print("\n> 3.")
            if len(exercise_list) > 4:
                print("Good work today!")
            else:
                print("Goodbye!")
            quit()

        else:
            print("Invalid choice, try again!")


if __name__ == "__main__":
    main()
