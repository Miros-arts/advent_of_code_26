WAYPOINTS: str = "roygbv"

# import the input as a single string
def get_robot_path(filename) -> str:
    with open(filename) as file:                        # now that's it's not a csv, it's a lot easier to inhale
        robot_path = file.read()
    return robot_path


class Train:
    # create a class so I can pass values around easier
    def __init__(self, filename: str, starting_point: str) -> None:
        self.robot_path: str = starting_point + get_robot_path(filename)
        self.distance_traveled: int = 0
        self.path_orig_len: int = len(self.robot_path)
        self.path_curr_len: int = self.path_orig_len
        

    # where is the train now?
    def current_waypoint(self):
        return self.robot_path[0]

    # where is the train going next?
    def next_waypoint(self):
        return self.robot_path[1]

    # move the train and track how far it moved
    def travel_to_next_waypoint(self) -> None:
        cur_index = WAYPOINTS.index(self.current_waypoint())            # find curr string index in WAYPOINTS ie: where on the loop is the train?
        next_index = WAYPOINTS.index(self.next_waypoint())              # find next string index in WAYPOINTS is: where on the loop is it going?
        if cur_index == next_index:                                     # if curr = next, samewaypoint, therefore add 6 to travel distance
            self.distance_traveled += 6
        elif cur_index < next_index:                                    # if curr < next: it's staying within a single loop, therefore distance = next - curr  
            self.distance_traveled += next_index - cur_index
        elif cur_index > next_index:                                    # if cur > next: it's going onto the next loop, so answer is (6 + next) - cur 
            self.distance_traveled += (6 + next_index) - cur_index
        

    # remove the previous waypoint
    def remove_last_waypoint(self) -> None:
        self.robot_path = self.robot_path[1:]




def main():
    #filename = "test.txt"
    filename = "input.txt"
    trainbot = Train(filename, "r")
    print(f"waypoint order: {WAYPOINTS}")
    print(f"Starting Path: {trainbot.robot_path}")

    while len(trainbot.robot_path) > 1:
        trainbot.travel_to_next_waypoint()
        trainbot.remove_last_waypoint()
    print(trainbot.distance_traveled)


main()
