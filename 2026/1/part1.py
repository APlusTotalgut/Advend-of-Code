import math

with open("data.txt") as lines:
    ordered = {}
    for row in lines:
        row = row.strip()
        if int(row) in ordered:
            ordered[int(row)] += 1
        else:
            ordered[int(row)] = 1

    sorted_dict = dict(sorted(ordered.items(), key=lambda item: item[1], reverse=True))
    result = math.prod(list(sorted_dict.keys())[0:3])
    print(result)