from collections import defaultdict

# Read the Old Gods' names from the input file
# Normalize the data by stripping whitespace, converting to lowercase, and splitting by spaces
with open(
    "08-The_Eldrich_Horror/hyperskill-dataset-117472477.txt",
    "r",
) as file:
    old_god_names = file.read().strip().lower().split(" ")

# Initialize a defaultdict with lists to group names by their sorted-letter signature
anagram_groups = defaultdict(list)

# Group names by their sorted letters to identify anagrams
for name in old_god_names:
    key = "".join(sorted(name))
    anagram_groups[key].append(name)

# Extract names that have no anagrams (i.e., appear alone in their group)
true_names = [names[0] for names in anagram_groups.values() if len(names) == 1]

# Print the first (and only) name that has no anagrams — the true name!
print(true_names[0])
