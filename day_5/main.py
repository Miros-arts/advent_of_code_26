from input import *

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

main()

# while value > 0 and < 10000
    # press key
    # if new value

