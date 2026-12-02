
# Exercise 1: BMI Calculator
def bmi_calculator():
    weight = float(input("Enter your weight (kg): "))
    height = float(input("Enter your height (m): "))

    bmi = weight / height ** 2

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"BMI score: {bmi:.1f}")
    print(f"Interpretation: {category}")


# Exercise 2: Grade Classifier
def grade_classifier():
    user_input = input("Enter student scores: please use the format [score1, score2, score3, ...]: ")
    scores = user_input.strip("[]").split(",")
    grades = []

    for score in scores:
        score = float(score)

        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"

        grades.append([score, grade])

    for item in grades:
        print(f"Score: {item[0]:.1f}, Grade: {item[1]}")


# Exercise 3: Simple Book Management System
def book_management_system():
    books = []

    error_message = (
        "Invalid input. Please use ADD, REMOVE, or SEARCH "
        "followed by the book title and author."
    )

    while True:
        command = input("Enter command: ").strip()

        if command == "EXIT":
            break

        elif command.startswith("ADD "):
            content = command[4:].split(",", 1)

            if len(content) != 2:
                print(error_message)
                continue

            title = content[0].strip()
            author = content[1].strip()

            if not title or not author:
                print(error_message)
                continue

            found = False

            for book in books:
                if book["title"] == title:
                    found = True
                    break

            if found:
                print("Book already exists.")
            else:
                books.append({
                    "title": title,
                    "author": author
                })
                print("Book added successfully.")

        elif command.startswith("REMOVE "):
            title = command[7:].strip()
            found = False

            for book in books:
                if book["title"] == title:
                    books.remove(book)
                    found = True
                    print("Book removed successfully.")
                    break

            if not found:
                print("Book not found")

        elif command.startswith("SEARCH "):
            title = command[7:].strip()
            found = False

            for book in books:
                if book["title"] == title:
                    print(f"Book found: {book['title']} by {book['author']}")
                    found = True
                    break

            if not found:
                print("Book not found")

        else:
            print(error_message)


# Choose which exercise to run
if __name__ == "__main__":
    pass
    # bmi_calculator()
    # grade_classifier()
    # book_management_system()
