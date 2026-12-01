
def num_to_letter(n):
    return chr(ord('a') + n)


with open('10/data_small.txt') as data:
    total = 0
    for l in data:
        splitted = l.split(' ')
        joltages = [int(i) for i in splitted[-1].strip().strip('{}').split(",")]
        #print(joltages)

        buttons = [[int(i) for i in s.strip('()').split(',')] for s in splitted[1:-1]]

        # change it to button number (a,b,c,d...) plus other button number and so on equals buttons presses
        # in order to do so I have to look into each list
        print(joltages)
        
        joltage_to_buttons = {i: [] for i in joltages}


        for joltage_i in range(0, len(joltages)):
            for ib, b in enumerate(buttons):
                if joltage_i in b:
                    joltage_to_buttons[joltages[joltage_i]].append(num_to_letter(ib))

        print(joltage_to_buttons)