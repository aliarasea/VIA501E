# Problem 6: Homework survey. Returns the hours spent on this homework and its
# difficulty level (1 = very easy ... 5 = very difficult), and writes them to
# homework1_survey.txt.


def problem6(hours=10, difficulty=3, output_file="homework1_survey.txt"):
    # The difficulty level must be between 1 and 5.
    if not 1 <= difficulty <= 5:
        raise ValueError("difficulty must be between 1 and 5")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Hours spent on this homework : {hours}\n")
        f.write(f"Difficulty level of this homework : {difficulty}\n")

    return hours, difficulty


problem6(5, 4)
