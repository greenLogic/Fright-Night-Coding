unique_letters = {}
solution = []

with open(
    "03-The_Game_Begins/hyperskill-dataset-117318675.txt",
    "r",
) as file:
    content = file.read()
    for digit in content:
        if digit in unique_letters:
            unique_letters[digit] += 1
        else:
            unique_letters[digit] = 1

solution = [key for key, value in unique_letters.items() if value == 1]
print(f"The place where the master of the mansion is the {''.join(solution)}")
