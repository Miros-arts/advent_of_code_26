#from test import SEED, PASS_START, PASS_LEN
from input import SEED, PASS_START, PASS_LEN
TARGET = "abcdeacbedccaedebcae"

def add_chars(seed:str, starting_point: int, num_chars_to_add: int) -> str:
    char_to_add = starting_point + num_chars_to_add - 1
    counter = num_chars_to_add

    while counter > 0:
        seed += seed[char_to_add]
        # print(f"adding {seed[char_to_add]}")
        counter -= 1
        char_to_add -= 1
        
    return seed


def main():
    seed_alg = SEED

    # password_start = PASS_START    # part 1
    password_start = PASS_START + 100000000000000    # pass 2

    seed_alg += seed_alg[0]
    starting_point = 1
    num_chars_to_add = 2
    
    while len(seed_alg) < (password_start + PASS_LEN):

        seed_alg = add_chars(seed_alg, starting_point, num_chars_to_add)
        starting_point += 1
        num_chars_to_add += 1

    #print(add_chars(SEED,1,2))
    #print(TARGET)

    password_loop: int = PASS_LEN
    pass_start: int = PASS_START - 1
    password: str = ""
    while password_loop > 0:
        password += seed_alg[pass_start]
        pass_start += 1
        password_loop -= 1

    print(f"Password is: {password}")


        


main()