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


def process_instructions(instructions: list[list[str]]):
    holy_number = START
    for instruction in instructions:
        if len(instruction) == 9:   # either an "if >"" or "if <""
            #print(instruction)
            #print(f"0: {instruction[0]}, 1: {instruction[1]}, 2: {instruction[2]}, 3: {instruction[3]}, 4: {instruction[4]}, 5: {instruction[5]}, 6: {instruction[6]}, 7: {instruction[7]}, 8: {instruction[8]}")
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

            
        




def main():
    #elf_code = get_instructions("test.txt")
    elf_code = get_instructions("input.txt")

    
    print(elf_code)

    process_instructions(elf_code)


main()