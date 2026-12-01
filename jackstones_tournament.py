scores = []
menu = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
choice = 0
sort_order = ["a", "d"]

def upd_score():
    print(f"Updated Scores: {scores}")

for i in range(1, 6):
    while True:
        try:
            score = int(input(f"Enter Score {i}: "))
            break

        except ValueError:
            print("Invalid input, please enter an integer")

    scores.append(score)

print(f"Original Scores: \n{scores}")
backup = scores.copy()
print("Backup successfully created.")

while choice != 12:

    while True:

        try:
            choice = int(input("\nEnter Choice: "))

            while choice not in menu:
                print("Invalid choice, please enter an integer from 1-12")
                choice = int(input("Enter Choice: "))

            break

        except ValueError:
            print("Invalid input, please enter an integer from 1-12")

    if choice == 1:
        print(f"Current Scores: {scores}")

    elif choice == 2:
        while True:

            try:
                add = int(input("Enter score to add: "))
                break

            except ValueError:
                print("Invalid input, please enter an integer")

        scores.append(add)
        upd_score()

    elif choice == 3:
        while True:
            try:
                insert = int(input("Enter score to insert: "))
                break

            except ValueError:
                print("Invalid input, please enter an integer")

        while True:
            try:
                index = int(input("What index to insert: "))

                while -(len(scores)) > index or index > (len(scores)):
                    print(f"Invalid index, please enter a number less than or equal to {len(scores)} or greater than or equal to {-(len(scores))}")
                    index = int(input("What index to insert: "))
                break

            except ValueError:
                print("Invalid index, please enter an integer")

        scores.insert(index, insert)
        upd_score()

    elif choice == 4:
        while True:
            try:
                remove = int(input("Enter score to remove: "))

                while remove not in scores:
                    print("Invalid score, that score does not exist")
                    remove = int(input("Enter score to remove: "))
                break

            except ValueError:
                print("Invalid input, please enter an integer score")

        scores.remove(remove)
        upd_score()

    elif choice == 5:
        if len(scores) == 0:
            print("There are no scores to remove.")
        else:
            scores.pop()
            upd_score()

    elif choice == 6:
        while True:
            try:
                search = int(input("Enter score to search: "))

                while search not in scores:
                    print("Invalid score, that score does not exist")
                    search = int(input("Enter score to search: "))
                break

            except ValueError:
                print("Invalid input, please enter an integer score")

        print(f"Number of Occurrences: {scores.count(search)}")
        print(f"First Index: {scores.index(search)}")

    elif choice == 7:
        if len(scores) == 0:
            print("No scores are available for statistics")
        else:
            print("===== SCORE STATISTICS =====")
            print(f"Scores: {scores}")
            print(f"Number of Scores: {len(scores)}")
            print(f"Total Score: {sum(scores)}")
            print(f"Average Score: {(sum(scores)/len(scores)):.2f}")
            print(f"Highest Score: {max(scores)}")
            print(f"Lowest Score: {min(scores)}")

    elif choice == 8:
        print("[A] Ascending \n[D] Descending")
        sort = input("Enter sorting order: ").strip().lower()

        while sort not in sort_order:
            print("Invalid input, please enter A or D")
            sort = input("Enter sorting order: ").strip().lower()

        if sort == "a":
            scores.sort()
            upd_score()
        elif sort == "d":
            scores.sort(reverse=True)
            upd_score()

    elif choice == 9:
        scores.sort(reverse=True)
        upd_score()

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        upd_score()

    elif choice == 11:
        scores = backup.copy()
        print("Original scores successfully restored.")
        upd_score()

print("Thank you for using the system!")