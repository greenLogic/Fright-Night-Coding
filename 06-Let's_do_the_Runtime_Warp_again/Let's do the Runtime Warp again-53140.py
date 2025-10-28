from math import ceil, sqrt

points = []
distances = []


def euclidean_higher_distances(p, q):
    return sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


with open(
    "06-Let's_do_the_Runtime_Warp_again/hyperskill-dataset-117430512.txt",
    "r",
) as file:
    for line in file:
        parts = list(map(int, line.strip().split(",")))
        points.append(parts)


for i in range(len(points) - 1):
    distance = euclidean_higher_distances(points[i], points[i + 1])
    if not distance.is_integer():
        distance = ceil(distance)

    distances.append(distance)

print(int(sum(distances)))
