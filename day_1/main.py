import csv

# take a csv file and returns it as a single list
def csv_to_list(filename) -> list[str]:
    input_data_raw: list[str] = []                                  # list creation
    with open(filename, mode='r', newline='') as file:              # hook into csv. takes the filename and info and sets it as a 'file' variable
        for row in csv.reader(file):                                # goes thru each row in the file...
            for item in row:                                        # gets the value stored in that row...
                input_data_raw.append(item)                         # and appends it to the list
    return input_data_raw

# takes the of data and converts it into a dictionary, counting the number of times each value appears in the list
def count_IDs(ID_list) -> dict[str,int]:                            
    input_tally: dict[str,int] = {}                                 # dictionary creation
    for i in ID_list:                                               # for each value in the list
        if i in input_tally:                                        # if the value exists in the dictionary...
            input_tally[i] += 1                                     # increase the counter by 1
        else:                                                       # otherwise...
            input_tally[i] = 1                                      # add the value and set the counter to 1
    return input_tally

# iterate thru the dictionary and find the ID with the highest count
def find_most_feq_ID(IDs: dict[str,int]) -> str:
    most_freq_id = None
    most_freq_id_count = 0
    for i in IDs:                                                   # for each key in the dictionary
        if IDs[i] >= most_freq_id_count:                            # if the key's value is higher than the count
            most_freq_id = i                                        # store the key
            most_freq_id_count = IDs[i]                             # and update the highest count
    return most_freq_id

# Find the 3 most frequent IDs and multiply them together, printing the output
def mult_3_most_freq_IDs(IDs: dict[str,int]) -> None:
    dict_of_ids = IDs
    id_1 = find_most_feq_ID(dict_of_ids)                            # the most frequent ID in the dictionary, stored
    del dict_of_ids[id_1]                                           # remove it
    
    id_2 = find_most_feq_ID(dict_of_ids)                            # next highest
    del dict_of_ids[id_2]

    id_3 = find_most_feq_ID(dict_of_ids)                            # and 3rd highest
    del dict_of_ids[id_3]

    print(f"Most Frequent ID: {int(id_1)}")                         # print the 3 IDs as integers
    print(f"Second Most Frequent ID: {int(id_2)}")
    print(f"Third Most Frequent ID: {int(id_3)}")

    id_sum = int(id_1)*int(id_2)*int(id_3)                          # as the 3 ids are strings, convert them to integers, and then multiply them together
    print(f"Multiplying the 3 most frequent IDs = {id_sum}")              # print the result

# iterate thru the dictionary and find the ID with the lowest count
def find_least_freq_id(IDs: dict[str,int]) -> str:
    least_freq_id = None
    least_freq_id_count = float("inf")
    for i in IDs:
        if IDs[i] <= least_freq_id_count:
            least_freq_id = i
            least_freq_id_count = IDs[i]
    return least_freq_id

# Find the 3 least frequent IDs and multiply them together, printing the output
def mult_3_least_freq_IDs(IDs: dict[str,int]) -> None:
    dict_of_ids = IDs
    id_1 = find_least_freq_id(dict_of_ids)
    del dict_of_ids[id_1]
    
    id_2 = find_least_freq_id(dict_of_ids)
    del dict_of_ids[id_2]

    id_3 = find_least_freq_id(dict_of_ids)
    del dict_of_ids[id_3]

    print(f"Least Frequent ID: {int(id_1)}")
    print(f"Second Least Frequent ID: {int(id_2)}")
    print(f"Third Least Frequent ID: {int(id_3)}")

    id_sum = int(id_1)*int(id_2)*int(id_3)
    print(f"Multiplying the 3 least frequent IDs =  {id_sum}")

def main () -> None:
    list_of_nums = csv_to_list('input_d1.csv')              # get the list of numbers
    dict_of_nums = count_IDs(list_of_nums)                  # convert it to a dictionary
    mult_3_most_freq_IDs(dict_of_nums)                      # process the dictionary for the 3 highest IDs
    mult_3_least_freq_IDs(dict_of_nums)                     # ditto lowest 3
    
    

main ()