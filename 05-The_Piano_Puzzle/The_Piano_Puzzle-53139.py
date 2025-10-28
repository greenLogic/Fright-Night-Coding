# Read the piano notes from the input file and strip whitespace
with open(
    "05-The_Piano_Puzzle/hyperskill-dataset-117436139.txt",
    "r",
) as file:
    piano_notes = list(file.read().strip())

# The target substring must contain all these musical notes at least once
musical_notes = ["A", "B", "C", "D", "E", "F", "G"]

# Initialize pointers for the sliding window
start = 0
end = 0
results = {}

# Apply sliding window over the piano notes; each iteration explores a new starting point
for start in range(len(piano_notes)):
    window = {}
    for end in range(start, len(piano_notes)):
        note = piano_notes[end]
        window[note] = window.get(note, 0) + 1

        # Check if all required musical notes are present at least once in the current window
        if all(note in window for note in musical_notes):
            # Update results if no previous result exists or if the current window is shorter
            if not results or (end - start + 1) < results["length"]:
                results = {
                    "position": start,
                    "length": end - start + 1,
                    "window": piano_notes[start : end + 1],
                }

# Print the shortest valid substring found
print("".join(results["window"]))
