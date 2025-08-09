from bitarray import bitarray
import hashlib


class Bloom_Filter:
    def __init__(self):
        bit_arr = bitarray(10000)
        bit_arr.setall(False)
        self.store = bit_arr

    def __hash_func(self, name):
        hash_object = hashlib.sha256(name.encode())
        hash_hex = hash_object.hexdigest()
        new_str = ""
        letters = set(["a", "b", "c", "d", "e", "f"])
        for dig in hash_hex:
            if dig not in letters:
                new_str += dig

        n = len(new_str)
        part_len = n // 3
        remainder = n % 3

        hash1 = new_str[:part_len + (1 if remainder > 0 else 0)][0:4]
        hash2 = new_str[part_len + (1 if remainder > 1 else 0): 2 * part_len + (1 if remainder > 0 else 0)][0:4]
        hash3 = new_str[2 * part_len + (1 if remainder > 1 else 0):][0:4]

        return hash1, hash2, hash3

    def __strip_whitespace(self, str):
        return str.rstrip().lstrip()

    def add_name(self, name):
        name = self.__strip_whitespace(name)
        print("Adding ", name)
        bits = self.__hash_func(name)
        self.store[int(bits[0])] = 1
        self.store[int(bits[1])] = 1
        self.store[int(bits[2])] = 1

    def check_name(self, input):
        input = self.__strip_whitespace(input)
        bits = self.__hash_func(input)
        is_stored = self.store[int(bits[0])] == 1 & self.store[int(
            bits[1])] == 1 & self.store[int(bits[2])] == 1
        if is_stored == True:
            return input + " probably exists"
        else:
            return input + " definitely does not exist"

    def print_arr(self):
        print(self.store)


bloom_filter = Bloom_Filter()
active = True
while active:
    print("----------------------------------------------------")
    print("1: Add Name\n2: Check Name\n3: See Data\n4: EXIT")
    selection = input("> Selection: ")
    if selection == "1":
        print("Add a single name, or multiple comma-seperated names")
        nameInput = input("> New name: ")
        names = nameInput.split(",")
        for name in names:
            bloom_filter.add_name(name)

    elif selection == "2":
        nameInput = input("> Check name: ")
        message = bloom_filter.check_name(nameInput)
        print("\n    ", message, "\n")

    elif selection == "3":
        bloom_filter.print_arr()

    elif selection == "4":
        active = False
    else:
        print("Invalid selection")
