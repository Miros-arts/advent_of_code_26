START = 2026

def get_instructions(filename: str) -> list[list[str]]:
    lines: list[str] = []
    with open(filename, "r") as file:                               # import the instructions
        mass_import = file.read()                                   # as one giant string
        lines = mass_import.split("\n")                             # split it into a list on new lines
        instruction_string = [line.split(" ") for line in lines]    # split each entry based on spaces, providing a list of lists
    return instruction_string


def process_greater(acc_string: list[str], curr_acc: int) -> int:
    if curr_acc < int(acc_string[8]):
        return curr_acc
    if acc_string[3] == "-":
        return process_subtract(acc_string, curr_acc)
    if acc_string[3] == "+":
        return process_add(acc_string, curr_acc)

    
def process_less_than(acc_string: list[str], curr_acc: int) -> int:
    if curr_acc > int(acc_string[8]):
        return curr_acc
    if acc_string[3] == "-":
        return process_subtract(acc_string, curr_acc)
    if acc_string[3] == "+":
        return process_add(acc_string, curr_acc)

def process_add(acc_string: list[str], curr_acc: int) -> int:
    curr_acc += int(acc_string[4])
    return curr_acc

def process_subtract(acc_string: list[str], curr_acc: int) -> int:
    new_acc = int(acc_string[2]) - curr_acc
    return new_acc


def process_instructions_pt1(instructions: list[list[str]]) -> None:
    holy_number = START
    for instruction in instructions:
        if len(instruction) == 9:   # either an "if >"" or "if <""
            #print(instruction)
            print(f"0: {instruction[0]}, 1: {instruction[1]}, 2: {instruction[2]}, 3: {instruction[3]}, 4: {instruction[4]}, 5: {instruction[5]}, 6: {instruction[6]}, 7: {instruction[7]}, 8: {instruction[8]}")
            if instruction[7] == ">":
                holy_number = process_greater(instruction, holy_number)
                #print(instruction, holy_number)
            if instruction[7] == "<":
                holy_number = process_less_than(instruction, holy_number)
                #print(instruction, holy_number)
        if len(instruction) == 5:   # either a flat "+" or "-"
            if instruction[3] == "+":
                holy_number = process_add(instruction, holy_number)
                #print(instruction, holy_number)
            if instruction[3] == "-":
                holy_number = process_subtract(instruction, holy_number)
                #print(instruction, holy_number)
    print(holy_number)

            
def reverse_inst(instructions: list[list[str]]) -> list[list[str]]:
    rev_inst = []
    count = len(instructions) - 1
    while count >= 0:
        rev_inst += [instructions[count]]
        count -= 1
    return rev_inst

def reverse_add(acc_string: list[str], acc_values: set[int]) -> set[int]:
    processed_values = set()
    for value in acc_values:
        new_value = value - int(acc_string[4])
        processed_values.add(new_value)
    return processed_values

def reverse_subtract(acc_string: list[str], acc_values: set[int]) -> set[int]:
    processed_values = set()
    for value in acc_values:
        new_value = int(acc_string[2]) - value
        processed_values.add(new_value)
    return processed_values

def reverse_greater(acc_string: list[str], acc_values: set[int]) -> set[int]:
    processed_values = set()
    for value in acc_values:
        if acc_string[3] == "+":
            condition = int(acc_string[4])
            executed_yes = value - condition
        if acc_string[3] == "-":
            condition = int(acc_string[2])
            executed_yes = condition - value

        check_condition = int(acc_string[8])

        if executed_yes > check_condition:
            processed_values.add(executed_yes)
        if value <= check_condition:
            processed_values.add(value)

    return processed_values



def reverse_less_than(acc_string: list[str], acc_values: set[int]) -> set[int]:
    processed_values = set()
    for value in acc_values:
        if acc_string[3] == "+":
            condition = int(acc_string[4])
            executed_yes = value - condition
        if acc_string[3] == "-":
            condition = int(acc_string[2])
            executed_yes = condition - value

        check_condition = int(acc_string[8])

        if executed_yes < check_condition:
            processed_values.add(executed_yes)
        if value >= check_condition:
            processed_values.add(value)

    return processed_values


def process_reverse_inst(instructions: list[list[str]]):
    possible_inputs: set[int] = set()
    possible_inputs.add(START)

    for instruction in instructions:
        print(instruction)
        if len(instruction) == 9:   # either an "if >"" or "if <""
            #print(f"{instruction[0]}, 1: {instruction[1]}, 2: {instruction[2]}, 3: {instruction[3]}, 4: {instruction[4]}, 5: {instruction[5]}, 6: {instruction[6]}, 7: {instruction[7]}, 8: {instruction[8]}")
            if instruction[7] == ">":
                possible_inputs = reverse_greater(instruction, possible_inputs)    
                
            if instruction[7] == "<":
                possible_inputs = reverse_less_than(instruction, possible_inputs)
                                
        if len(instruction) == 5:   # either a flat "+" or "-"
            if instruction[3] == "+":
                possible_inputs = reverse_add(instruction, possible_inputs)
                                
            if instruction[3] == "-":
                possible_inputs = reverse_subtract(instruction, possible_inputs)
        print(f"Possible inputs: {len(possible_inputs)}")
    return possible_inputs    
    



def main():
    elf_code = get_instructions("test.txt")
    #elf_code = get_instructions("input.txt")

    
    print(elf_code)
    process_instructions_pt1(elf_code)

    rev_elf_code = reverse_inst(elf_code)
    process_reverse_inst(rev_elf_code)
    


main()