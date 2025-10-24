from collections import Counter

directory = {}
with open("01-The_Wrong_reTurn/hyperskill-dataset-117254540.txt", "r") as file:
    content = file.read()
    for digit in content:
        if digit in directory:
            directory[digit] += 1
        else:
            directory[digit] = 1
    top_four = Counter(directory).most_common(4)

    solution = []
    for item, count in top_four:
        solution.append(item)

    result = "".join(solution)
    print(result)
