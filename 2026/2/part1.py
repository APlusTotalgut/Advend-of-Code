pattern = 'roygbv'
pattern_dict = {i : p for p, i in enumerate(pattern)}
pattern_dict
with open('data.txt') as data:
    data = data.readline().strip()
    start_point = 0
    end_point = None
    total_distance = 0
    for pos in data:
        end_point = pattern_dict[pos]
        distance = end_point - start_point
        if distance <= 0:
            distance = distance + 6
        start_point = end_point
        total_distance += distance

    print(total_distance)
