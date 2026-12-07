
def get_instructions(filename: str) -> list[list[str]]:
    lines: list[str] = []
    instruction_string_as_list: list[list[str]] = []
    with open(filename, "r") as file:
        mass_import = file.read()
        lines = mass_import.split("\n")
        instruction_string = [line.split(" ") for line in lines]
    return instruction_string
        
def process_known(list_of_inst: list[list[str]]) -> dict[str,list[int,int]]:
    known_coords: dict[str,list[int,int]] = {}
    
    for instruction in list_of_inst:
        if instruction[1] == "is" and instruction[2] == "at":
            known_coords[instruction[0]] = [int(num) for num in instruction[3].split(",")]
    return known_coords

def process_relative(list_of_inst: list[list[str]]) -> dict[str,list[int,int,str]]:
    relative_coords: dict[str,list[int,int,str]] = {}
    
    for instruction in list_of_inst:
        if instruction[1] == "is" and instruction[3] == "from":
            coord_string = [int(num) for num in instruction[2].split(",")]
            coord_string.append(instruction[4])
            relative_coords[instruction[0]] = coord_string 
    return relative_coords

def process_between(list_of_inst: list[list[str]]) -> dict[str,list[str,str]]:
    between_coords:dict[str,list[str,str]] = {}
    for instruction in list_of_inst:
        if instruction[1] == "is" and instruction[2] == "between":
            between_coords[instruction[0]] = [instruction[3],instruction[5]]
    return between_coords

def complete_coordinates(list_of_inst: list[list[str]]):
    known_coords = (process_known(list_of_inst))
    relative_coords = (process_relative(list_of_inst))
    between_coords = (process_between(list_of_inst))

    list_of_all_coords = []
    for i in known_coords:
        list_of_all_coords.append(i)
    for i in relative_coords:
        list_of_all_coords.append(i)
        list_of_all_coords.append(relative_coords[i][-1])
    for i in between_coords:
        list_of_all_coords.append(i)
        list_of_all_coords.append(between_coords[i][-1])
        list_of_all_coords.append(between_coords[i][0])

    set_of_all_coords = set(list_of_all_coords)
    list_of_all_coords = sorted(set_of_all_coords)
    num_of_coords = len(list_of_all_coords)
    print(list_of_all_coords)

    coord_database: dict[str,list[int,int]] = known_coords.copy()
    
    while len(coord_database) < num_of_coords:
        pass


def main():

    file = "test.txt"
    #file = "input.txt"

    instructions = get_instructions(file)
    print(instructions)
    print(process_known(instructions))
    print(process_relative(instructions))
    print(process_between(instructions))

    complete_coordinates(instructions)

main ()