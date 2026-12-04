pattern = 'roygbv'
pattern_dict = {i : p for p, i in enumerate(pattern)}
# what this program needs to do is just rearange the program first r then vbgyo for the longest distances
with open('data.txt') as data:

    data = data.readline().strip()
    letter_counter = {i : 0 for i in pattern}
    for pos in data:
        letter_counter[pos] += 1

    print(letter_counter)
    new_data = ''
    for letter in 'rvbgyo':
        new_data += letter * letter_counter[letter]
    start_point = 0
    end_point = None
    total_distance = 0
    for pos in new_data:
        end_point = pattern_dict[pos]
        distance = end_point - start_point
        if distance <= 0:
            distance = distance + 6
        start_point = end_point
        total_distance += distance

    print(total_distance)
