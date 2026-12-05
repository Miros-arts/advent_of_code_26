from input import *
from collections import deque
import csv

# in input.py:
# each key is stored as a sub-class of Key()
# each key has one variable and one method:
#   method: key.press([int]) -> int is a method that takes an input integer, does math/string manipulation/both, and returns an int
#   variable: key.label is a class.variable that stores the label (eg: [oct]) for the dictionary / error checking
# the 9 keys are then each created (key_1 to key_9)

def main():
    START = 0

    # create keyboard, value dictionary, and track sum
    keyboard: list[Key] = [key_1, key_2, key_3, key_4, key_5, key_6, key_7, key_8, key_9]
    key_tracker: dict[int:str] = {}
    sum_total = 0

    # Smash that microwave button!
    for key1 in keyboard:
        for key2 in keyboard:
            for key3 in keyboard:
                value1 = key1.press(START)
                value2 = key2.press(value1)
                value3 = key3.press(value2)
                key_combo = key1.label + key2.label + key3.label
                if value3 not in key_tracker:
                    print(f"New value! '{value3}': {key_combo}")
                    key_tracker[value3] = key_combo
                    sum_total += value3

    print(key_tracker)
    print(f"Sum of all numbers reachable: {sum_total}")


    test_dictionary = key_tracker                           # all the key values from part 1
    queue = deque(test_dictionary.keys())                   # add each key:value pair to a queue
    sum_total_pt_2 = sum_total                              # the important bit
    
    while queue:
        exist_value = queue.popleft()                       # my int in dictionary. run thru these starting at the first (aka leftmost) item in the dictionary
        exist_key_combo = test_dictionary[exist_value]      # the key combo in dictionary
                
        for key in keyboard:                                                        # mash another key...
            if key.press(exist_value) <= 0 or key.press(exist_value) > 9999:        # ...but stick within bounds of 4 chars
                continue
            elif key.press(exist_value) not in test_dictionary:                     # new value!
                new_combo = exist_key_combo + key.label
                new_value = key.press(exist_value)
                print(f"New value! '{new_value}': {new_combo}")
                test_dictionary[new_value] = new_combo                              # store the new value
                queue.append(new_value)                                             # add it to the end of the queue
                sum_total_pt_2 += new_value                                         # and sum the new value
                                                                                    # then: we go again!
        
    print(f"Sum of all numbers reachable: {sum_total_pt_2}")
    with open("output.csv", "w", newline="", encoding="utf-8") as f:                # just for fun, save the full list of numbers to a csv file
            writer=csv.writer(f)
            writer.writerows(test_dictionary.items())

main()



