import csv

def csv_to_list(filename) -> list[str]:
    input_data_raw: list[str] = []
    with open(filename, mode='r', newline='') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            for item in row:
                input_data_raw.append(item)
    return input_data_raw

def count_list(list) -> dict[str,int]:
    input_tally: dict[str,int] = {}
    for i in list:
        if i in input_tally:
            input_tally[i] += 1
        else:
            input_tally[i] = 1
    return input_tally


def main () -> None:
    list_of_nums = csv_to_list('input_d1.csv')
    dict_of_nums = count_list(list_of_nums)
    # print(list_of_nums)
    print(dict_of_nums)

main ()