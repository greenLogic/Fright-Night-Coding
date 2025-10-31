from collections import Counter

# Read the final puzzle
# Each line is stripped of whitespace and converted into a list of characters
# The result is a 2D grid of letters
with open("10-The_Good_Ending/hyperskill-dataset-117527219.txt", "r") as file:
    puzzle = [list(line.strip()) for line in file]

# Split each row into left and right halves
left = [row[:8] for row in puzzle]
right = [row[8:] for row in puzzle]

# Initialize list to store the final decoded message
secret_message = []

# For each row, count character frequencies and find the unmatched character on each side
for l_row, r_row in zip(left, right):
    l_counter = Counter(l_row)
    r_counter = Counter(r_row)

    # Filter characters that appear only once and are not present on the opposite side
    l_unique = [
        char for char, count in l_counter.items() if count == 1 and char not in r_row
    ]
    r_unique = [
        char for char, count in r_counter.items() if count == 1 and char not in l_row
    ]

    # Append the unmatched pair to the final message
    secret_message.append(l_unique[0] + r_unique[0])

# Output the decoded message
print("".join(secret_message))
