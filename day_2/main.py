WAYPOINTS: str = "roygbv"

# import the input as a single string
def get_robot_path(filename) -> str:
    with open(filename) as file:                        # now that's it's not a csv, it's a lot easier to inhale
        robot_path = file.read()
    return robot_path                                   # return the full input as single string


class Train:
    # create a class so I can pass values around easier
    def __init__(self, filename: str, starting_point: str) -> None:
        self.starting_path: str = starting_point + get_robot_path(filename)
        self.robot_path: str = self.starting_path
        self.distance_traveled: int = 0

    # where is the train now?
    def current_waypoint(self):                                         
        return self.robot_path[0]                                       # what is the first character in the path string?

    # where is the train going next?
    def next_waypoint(self):
        return self.robot_path[1]                                       # what is the next char in the path string?

    # move the train and track how far it moved
    def travel_to_next_waypoint(self) -> None:
        cur_index = WAYPOINTS.index(self.current_waypoint())            # find curr string index in waypoints ie: where on the loop is the train?
        next_index = WAYPOINTS.index(self.next_waypoint())              # find next string index in waypoints is: where on the loop is it going?
        if cur_index == next_index:                                     # if curr = next, same waypoint, therefore add the num of waypoints to travel distance
            self.distance_traveled += len(WAYPOINTS)
        elif cur_index < next_index:                                    # if curr < next: it's staying within a single loop, therefore distance = next - curr  
            self.distance_traveled += next_index - cur_index
        elif cur_index > next_index:                                    # if cur > next: it's going onto the next loop, so answer is (num waypoints + next) - cur 
            self.distance_traveled += (len(WAYPOINTS) + next_index) - cur_index
       
    # remove the previous waypoint
    def remove_last_waypoint(self) -> None:
        self.robot_path = self.robot_path[1:]                           # forget the first char in string ie: last waypoint

    # what is the maximum possible path?
    def reorder_waypoints(self) -> None:
        sort_order = "rvbgyo"                                            # assuming starting point of r, this would be the longest order possible. 
        messy_waypoints: str = self.starting_path                        # get a clean list of waypoints
        clean_waypoints: str = ""                                        # a clean slate
        clean_waypoints = "".join(sorted(messy_waypoints, key=sort_order.index))        # sort the string into the new string using the defined sort order. Join adds the chars one at a time.
        self.robot_path = clean_waypoints
                


def main():
    # filename = "test.txt"
    filename = "input.txt"
    trainbot = Train(filename, "r")

    print(f"waypoint order: {WAYPOINTS}")
    print(f"Starting Path: {trainbot.robot_path} length: {len(trainbot.robot_path)}")
    while len(trainbot.robot_path) > 1:         # while there's room on the path
        trainbot.travel_to_next_waypoint()
        trainbot.remove_last_waypoint()
    print(trainbot.distance_traveled)           # how far did it go?

    trainbot.distance_traveled = 0         # reset the counter

    trainbot.reorder_waypoints()
    print(f"waypoint order: {WAYPOINTS}")
    print(f"Reorganized Path: {trainbot.robot_path} length: {len(trainbot.robot_path)}")
    while len(trainbot.robot_path) > 1:
            trainbot.travel_to_next_waypoint()
            trainbot.remove_last_waypoint()
    print(trainbot.distance_traveled)

main()
