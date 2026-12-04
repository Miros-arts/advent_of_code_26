TREE = "#"
DIRT = "."

# import text in some way that tracks rows
def get_tree_plot(filename) -> list[str]:
    with open(filename) as file:                        # now that's it's not a csv, it's a lot easier to inhale
        tree_plot_full = file.read()                    # input the entire file as a string
        tree_plot = tree_plot_full.split("\n")          # split sting into a list based off each line
    return tree_plot                                   # return the full input

class Tree:
    def __init__(self, tree_plot) -> None:
        self.tree_plot = tree_plot
        self.curr_row = 0
        # self.curr_col = 0
        self.row_len = len(self.tree_plot[self.curr_row])
        self.col_depth = len(self.tree_plot[self.curr_row])
        self.total_squares_found = 0

    def square_found(self) -> None:
        self.total_squares_found += 1
        print("tree found!")

    def go_to_next_row(self) -> None:
        self.curr_row += 1

    def search_row_for_trees(self,curr_row) -> None:
        search_top_row = curr_row
        search_col = 0
        search_tree_plot = self.tree_plot

        # go over the entire current row and find all trees, and determine if they form any squares

        while search_col < self.row_len:                                        # while on this row
            move_counter = 1
            if search_tree_plot[search_top_row][search_col] == DIRT:            # is current plot a tree?  No.
                search_col += 1                                                 # go to next 
                print("not a tree")
            elif search_tree_plot[search_top_row][search_col] == TREE:          # is current plot a tree?  Yes!
                curr_tree_row = search_top_row
                curr_tree_col = search_col                                      # save our current location
                next_tree_col = search_col + 1                                  # where are we looking next
                print("tree found!")
                

                while next_tree_col < self.row_len:                             # find the next tree                                        
                    if search_tree_plot[curr_tree_row][next_tree_col] == DIRT:  # That's dirt!
                        next_tree_col += 1
                        move_counter += 1
                        print(f"...found dirt, moved {move_counter}")
                    
                    elif search_tree_plot[curr_tree_row][next_tree_col] == TREE: # found the next tree!
                        # look down and accross the distance we moved. are they both trees?
                        print(f"...found tree, moved {move_counter}!")
                        print(f"looking across {move_counter} and down same from {1 + curr_tree_row}:{1 + curr_tree_col}")
                        
                        if curr_tree_row + move_counter + 1 > self.row_len or curr_tree_col + move_counter + 1 > self.row_len:
                            print("out of bounds!")
                        elif search_tree_plot[curr_tree_row + move_counter][curr_tree_col] == TREE and search_tree_plot[curr_tree_row + move_counter][next_tree_col] == TREE:
                            # found a square!
                            self.total_squares_found += 1
                            print(f"found square #{self.total_squares_found}")
                        else:
                            print("no squares here!")
                        move_counter += 1
                        next_tree_col += 1
                
                search_col += 1

    def loop_thru_rows_looking_for_trees(self) -> None:
        search_row = self.curr_row
        while search_row < self.col_depth:
            self.search_row_for_trees(search_row)
            search_row += 1
        print(f"I found {self.total_squares_found} total squares")



        # is the current item a tree? -> if no, go next
            # if it is...
            # find next tree on row and count spaces
            # when tree found, look down that # spaces. 
            # Is that also a tree? -> if no, go next
            # look across same number of spaces. 
            # is that also a tree? -> if no, go next
        # loop until end of row for current tree




# find next tree on same row
    # do it againe
    # end of row? start next row
# loop until no more rows


#def main():
    #my_field_1 = Tree(get_tree_plot("test_1sq.txt"))
    #print(f"1 sq test: {my_field_1.tree_plot}")
    
    #my_field_1.loop_thru_rows_looking_for_trees()
    
    
    #my_field_2 = Tree(get_tree_plot("test_2sq.txt"))
    #print(f"2 sq test: {my_field_2.tree_plot}")
    #my_field_2.loop_thru_rows_looking_for_trees()
    
    
    #my_field_5 = Tree(get_tree_plot("test_5sq.txt"))
   # print(f"5 sq test: {my_field_5.tree_plot}")
    #my_field_5.loop_thru_rows_looking_for_trees()
    

    # get_tree_plot("input.txt")

def main():
    my_field = Tree(get_tree_plot("input.txt"))
    my_field.loop_thru_rows_looking_for_trees()

main()