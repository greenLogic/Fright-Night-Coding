# Read the Old Gods' names from the input file
# Normalize the data by stripping whitespace, converting to lowercase, and splitting by spaces
with open(
    "08-The_Eldrich_Horror/hyperskill-dataset-117472477.txt",
    "r",
) as file:
    old_god_names = file.read().strip().lower().split(" ")

# Initialize a set to keep track of names that have at least one anagram
discarded_names = set()

# Create a set of all unique names for later comparison
old_to_set = set(old_god_names)

# Compare each name with every other name that comes after it in the list
# If two names are anagrams (i.e., their sorted letters match), discard both
for start in range(len(old_god_names) - 1):
    for end in range(start + 1, len(old_god_names)):
        if sorted(old_god_names[start]) == sorted(old_god_names[end]):
            discarded_names.add(old_god_names[start])
            discarded_names.add(old_god_names[end])
            break

# Filter out all names that were marked as having anagrams
# The remaining names are candidates for the true name
possible_names = [name for name in old_god_names if name not in discarded_names]

# Print the first (and only) name that has no anagrams — the true name!
print(possible_names[0])
