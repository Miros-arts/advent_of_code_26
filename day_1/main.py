import csv

def csv_to_list(filename) -> list[str]:
    input_data_raw: list[str] = []
    with open(filename, mode='r', newline='') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            for item in row:
                input_data_raw.append(item)
    return input_data_raw

def count_IDs(ID_list) -> dict[str,int]:
    input_tally: dict[str,int] = {}
    for i in ID_list:
        if i in input_tally:
            input_tally[i] += 1
        else:
            input_tally[i] = 1
    return input_tally

def find_most_feq_ID(IDs: dict[str,int]) -> str:
    most_freq_id = 0
    most_freq_id_count = 0
    for i in IDs:
        if IDs[i] >= most_freq_id_count:
            most_freq_id = i
            most_freq_id_count = IDs[i]
    return most_freq_id



def main () -> None:
    list_of_nums = csv_to_list('input_d1.csv')
    print(len(list_of_nums))
    dict_of_nums = count_IDs(list_of_nums)
    
    id_1 = find_most_feq_ID(dict_of_nums)
    del dict_of_nums[id_1]
    
    id_2 = find_most_feq_ID(dict_of_nums)
    del dict_of_nums[id_2]

    id_3 = find_most_feq_ID(dict_of_nums)
    del dict_of_nums[id_3]

    print(f"First ID: {int(id_1)}")
    print(f"Second ID: {int(id_2)}")
    print(f"Third ID: {int(id_3)}")

    id_sum = int(id_1)*int(id_2)*int(id_3)
    print(f"sum of 3 IDs: {id_sum}")

main ()