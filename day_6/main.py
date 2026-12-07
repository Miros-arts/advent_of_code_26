import re


def get_grid_plots(filename) -> dict[int,list[int,int,]]:
    grid_plots: dict[int:list[int,int,]] = {}
    with open(filename, "r") as file:
        for line in file:
            key, values = line.strip().split("-")
            grid_plots[int(key)] = [int(x) for x in values.split(",")]
    sorted_grid_plots = dict(sorted(grid_plots.items(), key = lambda item: item[0]))
    return sorted_grid_plots

def link_up_lights(grid: dict[int,list[int,]]) -> dict[int,list[int,]]:

    missing_nums = {}
    for i in grid:
        connections = len(grid[i]) - 1
        #print(f"i: {i} grid[{i}]: {grid[i]}. connections = {connections}")
        while connections >= 0:
            if grid[i][connections] not in grid:
                new_num = grid[i][connections]
                #insert_as_list = []
                #insert_as_list.append(i)
                #missing_nums[new_num] = insert_as_list
                missing_nums[new_num] = [i]
            #print(f"i: {i} grid[{i}]: {grid[i]}. connections = {connections}. grid[i][connections]: {grid[i][connections]}")
            connections -= 1
    
    full_grid = {}
    for key in grid:
        full_grid[key] = grid[key]
    for key in missing_nums:
        full_grid[key] = missing_nums[key]

    print(f"full Grid: {full_grid}")
    
    for i in full_grid:
        for key in full_grid:
            if i in full_grid[key] and key not in full_grid[i]:
                full_grid[i].append(key)          
    return full_grid

def obliterate_sides_corners(grid: dict[int,list[int,]]) -> dict[int,list[int,]]:
    new_grid: dict[int,list[int,]] = {}
    removal_cord: list[int] = []
    for i in grid:                      # take the full grid
        if len(grid[i]) == 4:           # if it has 4 coordinates, then it is not on a side or corner of the grid
            new_grid[i] = grid[i].copy() # add it to a new dictionary, as we want to keep it
        else:                           
            removal_cord.append(i)      # any remaining are corners or sides. Add those to a list for removal

    for i in new_grid:                  # in our new dictionary of kept coordinates
        for cord in removal_cord:       # go thru our list of corners and sides
            if cord in new_grid[i]:     
                new_grid[i].remove(cord)    # and remove those from the coordinates of the grid
    print(f"Removing: {removal_cord}")
    return new_grid

def determine_center(grid: dict[int,list[int,]]):
    trimmed = grid.copy()
    while len(trimmed) > 1:
        trimmed = obliterate_sides_corners(trimmed)
        print(trimmed)
    return list(trimmed)[0]
    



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