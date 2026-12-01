scores = []

for i in range(1,6):
    score = int(input(f"Enter score {i}: "))
    while score < 0 or score > 10:
        print("Invalid score! Enter a score from 0 to 10.")
        score = int(input(f"Enter score {i}: "))

    scores.append(score)

print(f"Original Scores: {scores}")
backup = scores.copy()

choice = 0
while choice != 12:
    print()
    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"Scores: {scores}")

    elif choice == 2:
        add_score = int(input("Enter score to add: "))

        while add_score < 0 or add_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            add_score = int(input("Enter score to add: "))

        scores.append(add_score)

    elif choice == 3:
        insert_score = int(input("Enter score to insert: "))

        while insert_score < 0 or insert_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            insert_score = int(input("Enter score to insert: "))

        index = int(input("Enter index to insert: "))
        scores.insert(index, insert_score)

    elif choice == 4:
        remove_score = int(input("Enter score to remove: "))

        while remove_score < 0 or remove_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            remove_score = int(input("Enter score to remove: "))

        scores.remove(remove_score)

    elif choice == 5:
        pop_score = int(input("Enter score to remove: "))

        while pop_score < 0 or pop_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            pop_score = int(input("Enter score to remove: "))

        scores.pop(pop_score)
        print(f"Removed score: {pop_score}")

    elif choice == 6:
        search_score = int(input("Enter score to search: "))
        
        while search_score < 0 or search_score > 10:
            print("Invalid score! Enter a score from 0 to 10.")
            search_score = int(input("Enter score to search: "))

        print(f"Number of occurrences: {scores.count(search_score)}")
        print(f"First Index: {scores.index(search_score)}")

    elif choice == 7:
        print("===== SCORE STATISTICS =====")
        print(f"Scores: {scores}")
        print(f"Total Score: {sum(scores)}")
        print(f"Average Score: {sum(scores)/len(scores):.2f}")
        print(f"Highest Score: {max(scores)}")
        print(f"Lowest Score: {min(scores)}")

    elif choice == 8:
        print("[A] Ascending")
        print("[D] Descending")
        sort = input("Enter sorting order: ").upper().strip()

        if sort == "A":
            print(f"Sorted Scores: {scores.sort()}")

        elif sort == "D":
            print(f"Sorted Scores: {scores.sort(reverse=True)}")

    elif choice == 9:
        scores.reverse()
        print(f"Reversed Scores: {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print(f"Current Scores: {scores}")

    elif choice == 11:
        print("Original scores have been successfully restored.")
        print(f"Original Scores: {scores}")

print("Thank you for using the system!")