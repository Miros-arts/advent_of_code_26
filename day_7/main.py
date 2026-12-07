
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
    
    while "SHOVEL" not in coord_database:
        for coord_1 in relative_coords:
            # ex: coord_1 is x,y from coord_2
            # format:  coord_1: [x, y, coord2]
            coord_2 = relative_coords[coord_1][-1]
            if coord_1 not in coord_database and coord_2 in coord_database:
                x = coord_database[coord_2][0] + relative_coords[coord_1][0]
                y = coord_database[coord_2][1] + relative_coords[coord_1][1]
                coord_database[coord_1] = [x,y]

        for coord_1 in between_coords:
            #ex: coord_1 is between coord_2 and coord_3
            # format: coord_1: [coord_2, coord_3]
            coord_2 = between_coords[coord_1][0]
            coord_3 = between_coords[coord_1][1]
            if coord_1 not in coord_database and coord_2 in coord_database and coord_3 in coord_database:
                coord_2_x = coord_database[coord_2][0]
                coord_2_y = coord_database[coord_2][1]
                
                coord_3_x = coord_database[coord_3][0]
                coord_3_y = coord_database[coord_3][1]

                coord_1_x = int((coord_2_x + coord_3_x)/2)
                coord_1_y = int((coord_2_y + coord_3_y)/2)
                coord_database[coord_1] = [coord_1_x,coord_1_y]

        print(coord_database)
    return f"SHOVEL coordinates: {coord_database["SHOVEL"]}"


def main():

    #file = "test.txt"
    file = "input.txt"

    instructions = get_instructions(file)
    print(instructions)
    print(process_known(instructions))
    print(process_relative(instructions))
    print(process_between(instructions))

    print(complete_coordinates(instructions))

main ()