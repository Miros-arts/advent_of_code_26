# import the .txt file and save it as a sorted dictionary
def get_grid_plots(filename: str) -> dict[int, list[int]]:                              
    grid_plots: dict[int, list[int]] = {}                                               # create dictionary
    with open(filename, "r") as file:
        for line in file:
            key, values = line.strip().split("-")                                       # take each line and split it on "-". Everyhting before is the key, everything after is the values
            grid_plots[int(key)] = [int(x) for x in values.split(",")]                  # create the key as an integer, and split the values on each ",", saving them as a [list] of integers.
    sorted_grid_plots = dict(sorted(grid_plots.items(), key = lambda item: item[0]))    # sort the dictionary based on the key values
    return sorted_grid_plots

# make sure all lights are listed, and each list lists of its connections
def link_up_lights(grid: dict[int, list[int]]) -> dict[int, list[int]]:
# our dictionary is stored as [light: connections]... but some of the lights are not included in the list. They are only listed in the connections to other lights. 
# first, add the missing lights to a new dictionary, and one light we know it is connected to
    missing_nums = {}                                   # new dictionary of missing lights
    for i in grid:                                      # loop thru our main dictionary
        for connection in grid[i]:                      # then loop thru the connections listed for each light
            if connection not in grid:                  # if the connection is not listed as a light
                missing_nums[connection] = [i]          # add it to a new dictionary, with the known connection
            # To see what each variable is at each step, because it hurt my head, use this print:
            # print(f"i: {i} grid[i]: {grid[i]}. connection = {connection}.")
    
    full_grid: dict[int, list[int]] = {}                # create a new dictionary, then merge the dictionary of missing lights with our original dictionary
    for key in grid:
        full_grid[key] = grid[key]
    for key in missing_nums:
        full_grid[key] = missing_nums[key]

    # now that all the lights are listed, make sure that all connections are listed for all lights    
    for i in full_grid:                                             # light
        for key in full_grid:                                       # connection
            if i in full_grid[key] and key not in full_grid[i]:     # if light is listed, and connection is missing from its list 
                full_grid[i].append(key)                            # add the connection to the list
    
    return full_grid                                                # return the full list of all lights and all of their connections

def obliterate_sides_corners(grid: dict[int, list[int]]) -> dict[int, list[int]]:
    # identify the lights that are on the outside edges of the grid. Remove all of those lights until we are left with only one remaining light: the one in the center
    new_grid: dict[int, list[int]] = {}         
    removal_cord: list[int] = []
    for i in grid:                          # take the full grid
        if len(grid[i]) == 4:               # if it has 4 coordinates, then it is not on a side or corner of the grid
            new_grid[i] = grid[i].copy()    # add it to a new dictionary, as we want to keep it
        else:                           
            removal_cord.append(i)          # any remaining are corners or sides. Add those to a list for removal

    for i in new_grid:                      # in our new dictionary of kept coordinates
        for cord in removal_cord:           # go thru our list of corners and sides
            if cord in new_grid[i]:     
                new_grid[i].remove(cord)    # and remove those from the coordinates of the grid
    print(f"Removing: {removal_cord}")
    return new_grid

def determine_center(grid: dict[int, list[int]]) -> int:
    trimmed = grid.copy()                               # create the dictionary to be processed
    while len(trimmed) > 1:                             # loop until there is only one entry left in the dictionary
        trimmed = obliterate_sides_corners(trimmed)
        print(trimmed)
    return list(trimmed)[0]                             # return the number of the center light
    
def main():
    # print(get_grid_plots("input.txt"))
    # print(get_grid_plots("test.txt"))
    # print(get_grid_plots("test2.txt"))
    
    instruction_manual = get_grid_plots("input.txt")
    #instruction_manual = get_grid_plots("test.txt")
    #instruction_manual = get_grid_plots("test2.txt")

    full_grid = (link_up_lights(instruction_manual))

    print(f"Full Grid: {full_grid}")
    print(f"Center = {determine_center(full_grid)}")

    



main()