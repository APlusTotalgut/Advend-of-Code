



with open('data_small.txt') as data:
    total = 0
    for l in data:
        splitted = l.split(' ')
        joltages = [int(i) for i in splitted[-1].strip().strip('{}').split(",")]
        #print(joltages)

        buttons = [[int(i) for i in s.strip('()').split(',')] for s in splitted[1:-1]]
        joltage_to_buttons = [[] for i in joltages]

        for i in range(0, len(joltages)):
            for ib, b in enumerate(buttons):
                if i in b:
                    joltage_to_buttons[i].append(ib)
        #print(joltage_to_buttons)

        empty_joltages = [0 for i in range(0, len(joltages))]
        
        for i, j in enumerate(joltages):

            buttons_to_press = joltage_to_buttons[i]
            press_possibilities = []
            for i in range(0, j + 1):
                press_possibilities.append([j - i, i])

            for p in press_possibilities:
                
        found = 0

    print(total)
