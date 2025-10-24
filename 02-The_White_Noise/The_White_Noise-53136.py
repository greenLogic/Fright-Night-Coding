degrees = 0
with open("02-The_White_Noise/hyperskill-dataset-117286260.txt", "r") as file:
    content = file.read()

    replaced_content = content.replace("\n", "")
    splitted_content = replaced_content.split(",")

    for turn in splitted_content:
        degrees += int(turn)

    print(f"Degrees turn after turn: {degrees}")
    print(f"Degrees after all the turns: {degrees % 360}")
