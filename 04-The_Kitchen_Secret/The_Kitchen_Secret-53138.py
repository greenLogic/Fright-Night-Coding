# Read the instructions from the input file and preserve possible trailing empty line
instructions = []
with open(
    "04-The_Kitchen_Secret/hyperskill-dataset-117361552.txt",
    "r",
) as file:
    raw = file.read()
    for line in raw.split("\n"):
        # Normalizing and removing empty tokens
        instruction = [
            tok.strip().upper() for tok in line.split(",") if tok.strip() != ""
        ]
        instructions.append(instruction)

# Keymap positions with coordinates
positions = {
    "A": (0, 0),
    "B": (0, 1),
    "C": (0, 2),
    "D": (0, 3),
    "E": (1, 0),
    "F": (1, 1),
    "G": (1, 2),
    "H": (1, 3),
    "I": (2, 0),
    "J": (2, 1),
    "K": (2, 2),
    "L": (2, 3),
    "M": (3, 0),
    "N": (3, 1),
    "O": (3, 2),
    "P": (3, 3),
}

# Coordinate deltas for each direction
directions = {"UP": (-1, 0), "DOWN": (1, 0), "LEFT": (0, -1), "RIGHT": (0, 1)}

# Lookup table to achieve O(1) on the search
coords_to_letter = {coords: letter for letter, coords in positions.items()}

code = []

# Each instruction starts at A (0, 0)
for instruction in instructions:
    x = 0
    y = 0
    # Apply only valid direction tokens
    for move in instruction:
        if move not in directions:
            continue
        new_x = x + directions[move][0]
        new_y = y + directions[move][1]
        # Update position only if within bounds
        if 0 <= new_x <= 3 and 0 <= new_y <= 3:
            x = new_x
            y = new_y
    # Append the final letter for this instruction
    letter = coords_to_letter[(x, y)]
    code.append(letter)

print("".join(code))
