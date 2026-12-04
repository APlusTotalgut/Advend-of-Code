pattern = 'roygbv'
pattern_dict = {i : p for p, i in enumerate(pattern)}
# what this program needs to do is just rearange the program first r then vbgyo for the longest distances
with open('data.txt') as data:

    data = data.readline().strip()
    letter_counter = {i : 0 for i in pattern}
    for pos in data:
        letter_counter[pos] += 1

    minus_after = 1
    total_distance = 0
    for count in letter_counter.values():
        if count == 0:
            minus_after += 1
        else:
            total_distance += ((count - 4) * 6) + (count - minus_after)
            minus_after = 1
    print(total_distance)