
def get_instructions(filename: str) -> list[list[str]]:
    lines: list[str] = []
    with open(filename, "r") as file:                               # import the instructions
        mass_import = file.read()                                   # as one giant string
        lines = mass_import.split("\n")                             # split it into a list on new lines
        instruction_string = [line.split(" ") for line in lines]    # split each entry based on spaces, providing a list of lists
    return instruction_string

        
def process_known(list_of_inst: list[list[str]]) -> dict[str,list[int,int]]:            # known cordinates, provided as:  "coord is at x,y"
    known_coords: dict[str,list[int,int]] = {}                                          # create a dictionary to hold these instructions
    
    for instruction in list_of_inst:                                                    # go thru the entire list
        if instruction[1] == "is" and instruction[2] == "at":                           # identify the known entries
            known_coords[instruction[0]] = [int(num) for num in instruction[3].split(",")]      # copy them into the dictionary in the format 'coord': [x,y]
    return known_coords                                                                    # return the dictionary


def process_relative(list_of_inst: list[list[str]]) -> dict[str,list[int,int,str]]:      # coords which are relative to one other point, povided as: "coord is x,y from coord_2"
    relative_coords: dict[str,list[int,int,str]] = {}                                    # create a dictionary to hold these instructions
    
    for instruction in list_of_inst:                                                     # go thru the entire list   
        if instruction[1] == "is" and instruction[3] == "from":                          # identify the relative entries
            coord_string = [int(num) for num in instruction[2].split(",")]               # get the x and y coords seperate and in a list
            coord_string.append(instruction[4])                                          # append coord_2
            relative_coords[instruction[0]] = coord_string                               # copy them into the dictionary in the format 'coord: [x,y,coord_2]'
    return relative_coords                                                               # return the dictionary


def process_between(list_of_inst: list[list[str]]) -> dict[str,list[str,str]]:           # coords which are between two other coords, provided as "coord is between coord_2 and coord_3"
    between_coords:dict[str,list[str,str]] = {}                                          # create a dictionary to hold these instructions
    
    for instruction in list_of_inst:                                                     # go thru the entire list  
        if instruction[1] == "is" and instruction[2] == "between":                       # identify the between entries
            between_coords[instruction[0]] = [instruction[3],instruction[5]]             # copy them into a dictionary in the format 'coord: [coord_2, coord_3]'
    return between_coords


def complete_coordinates(list_of_inst: list[list[str]]):                                # loops thru the 3 types of coordinates, and uses known information to solve unknown information
    known_coords = (process_known(list_of_inst))                                        # get known coord dict
    relative_coords = (process_relative(list_of_inst))                                  # get relative dict
    between_coords = (process_between(list_of_inst))                                    # get between dict

    coord_database: dict[str,list[int,int]] = known_coords.copy()                       # create a solved database, and add known coords to it
    
    while "SHOVEL" not in coord_database:                                               # what are we looking for? Loop thru the two solvers below until it is found
        for coord_1 in relative_coords:                                                 # loop thru relative coords
            # ex: coord_1 is x,y from coord_2
            # format:  coord_1: [x, y, coord2]
            coord_2 = relative_coords[coord_1][-1]                                      # get the coord letter referred to
            if coord_1 not in coord_database and coord_2 in coord_database:             # if coord_2's coordinates are in the solved database, but coord_1 is not
                x = coord_database[coord_2][0] + relative_coords[coord_1][0]            # do the math to find the coordinates of coord 1
                y = coord_database[coord_2][1] + relative_coords[coord_1][1]            
                coord_database[coord_1] = [x,y]                                         # add coord_1 to the solved dict

        for coord_1 in between_coords:                                                  # loop thru between codes. coord_1's xy is unknown
            #ex: coord_1 is between coord_2 and coord_3
            # format: coord_1: [coord_2, coord_3]
            coord_2 = between_coords[coord_1][0]                                        # coord_2 might be known
            coord_3 = between_coords[coord_1][1]                                        # coord_3 might be known
            if coord_1 not in coord_database and coord_2 in coord_database and coord_3 in coord_database:  # if coord_1 is unknown, but 2 and 3 are known
                coord_2_x = coord_database[coord_2][0]                                  # get the x and y coord s of 2 and 3
                coord_2_y = coord_database[coord_2][1]
                
                coord_3_x = coord_database[coord_3][0]
                coord_3_y = coord_database[coord_3][1]

                coord_1_x = int((coord_2_x + coord_3_x)/2)                              # add em together and div by 2 to get the middle point
                coord_1_y = int((coord_2_y + coord_3_y)/2)
                coord_database[coord_1] = [coord_1_x,coord_1_y]                         # coord 1 is at the xy middle points

        print(coord_database)                                                           # print the known coord dict and restart the loop
    return f"SHOVEL Coordinates: {coord_database["SHOVEL"]}"                            # once the loop ends, print the output


def main():

    file = "test.txt"
    #file = "input.txt"

    instructions = get_instructions(file)
    print(complete_coordinates(instructions))

main ()