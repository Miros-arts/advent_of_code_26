from input import *

# in input.py, each key is stored as a sub-class of Key()
# each key has one variable and one method:
# method: key.press([int]) -> int is a method that takes an input, does math, and returns an int
# variable: key.label is a class.variable that stores the label (eg: [oct]) for the dictionary / error checking

def main():
    START = 0

    # create value dictionary and track sum
    sum_total = 0
    key_tracker: dict[int:str] = {}

    # press each keyboard key once, track value and key pressed.
    for key1 in keyboard:
        value = key1.press(START)
        key_combo = key1.label
        if value not in key_tracker:
            print(f"New Value! '{value}': {key_combo}")
            key_tracker[value] = key_combo
            sum_total += value

    # do it again, pressing each one twice
    for key1 in keyboard:
        for key2 in keyboard:
            value1 = key1.press(START)
            value2 = key2.press(value1)
            key_combo = key1.label + key2.label
            if value2 not in key_tracker:
                print(f"New value! '{value2}': {key_combo}")
                key_tracker[value2] = key_combo
                sum_total += value2

    # and one final time, three presses only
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
    print(sum_total)


main()