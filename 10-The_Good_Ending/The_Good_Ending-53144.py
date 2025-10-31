# Read the final puzzle
# Each line is stripped of whitespace and converted into a list of characters
# The result is a 2D grid of letters
with open("10-The_Good_Ending/hyperskill-dataset-117527219.txt", "r") as file:
    puzzle = [list(line.strip()) for line in file]

# Create lists to hold the left and right halves of each row
left = []
right = []

# Split each row into left and right halves
for row in puzzle:
    left.append(row[:8])
    right.append(row[8:])

# For each side, collect characters that appear only on one side and not on the other
# ⚠️ Assumes each unmatched character appears exactly once on its side
result_left = [
    character
    for left_row, right_row in zip(left, right)
    for character in left_row
    if character not in right_row
]

result_right = [
    character
    for left_row, right_row in zip(left, right)
    for character in right_row
    if character not in left_row
]

# Build the final secret message by pairing unmatched characters from each side
secret_message = []

# Combine each unmatched pair and append to the final message
for pair in zip(result_left, result_right):
    secret_message.append("".join(pair))

# Output the decoded message
print("".join(secret_message))
