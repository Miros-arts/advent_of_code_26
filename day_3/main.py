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
        self.col_depth = 0
        self.total_squares_found = 0

    def square_found(self) -> None:
        self.total_squares_found += 1
        print("tree found!")

    def go_to_next_row(self) -> None:
        self.curr_row += 1

    def search_row_for_trees(self,curr_row) -> None:
        search_top_row = curr_row
        search_col = None
        search_bot_row = None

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


def main():
    my_field_1 = Tree(get_tree_plot("test_1sq.txt"))
    print(f"1 sq test: {my_field_1.tree_plot}")
    print(my_field_1.tree_plot[0][0])
    
    
    my_field_2 = Tree(get_tree_plot("test_2sq.txt"))
    print(f"2 sq test: {my_field_2.tree_plot}")
    print(my_field_2.tree_plot[0][0])
    
    
    my_field_5 = Tree(get_tree_plot("test_5sq.txt"))
    print(f"5 sq test: {my_field_5.tree_plot}")
    print(my_field_5.tree_plot[0][0])
    

    # get_tree_plot("input.txt")

main()