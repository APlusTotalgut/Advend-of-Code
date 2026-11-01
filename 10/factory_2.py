
def recursive(pattern, buttons, combination_list, empty_joltages):
    new_combination_list = []
    for comp in combination_list:
        for b in range(0, len(buttons)):
            empty_joltages_cp = empty_joltages.copy()
            comp_cp = comp.copy()
            comp_cp.append(b)
            new_combination_list.append(comp_cp)
            for button in comp_cp:
                for switch in buttons[button]:
                    empty_joltages_cp[switch] += 1

            if empty_joltages_cp == pattern:
                return comp_cp
            
    return recursive(pattern, buttons, new_combination_list, empty_joltages) 


with open('data.txt') as data:
    total = 0
    for l in data:
        splitted = l.split(' ')
        joltages = [int(i) for i in splitted[-1].strip().strip('{}').split(",")]
        print(joltages)

        buttons = [[int(i) for i in s.strip('()').split(',')] for s in splitted[1:-1]]
        empty_joltages = [0 for i in range(0, len(joltages))]
        found = 0
        combination_list = []
        for i, b in enumerate(buttons):
            empty_joltages_cp = empty_joltages.copy()
            for switch in b:
                empty_joltages_cp[switch] += 1
            if empty_joltages_cp == joltages:
                found = 1
                break
            combination_list.append([i])

        if found == 0:
            comp = recursive(joltages, buttons, combination_list, empty_joltages)
            total += len(comp)
        else:
            total += 1

    print(total)
