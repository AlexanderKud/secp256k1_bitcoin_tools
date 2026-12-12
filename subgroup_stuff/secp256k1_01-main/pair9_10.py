def calculate_result(number, mod):
    return (number * pow(9, -1, mod)) % mod
def generate_numbers(start, mod):
    end = start + 10
    numbers_9 = []
    numbers_10 = []
    for i in range(start, end):
        result_9 = calculate_result(i, mod)
        result_10 = (i * pow(10, -1, mod)) % mod
        numbers_9.append(result_9)
        numbers_10.append(result_10)
    return numbers_9, numbers_10, list(range(start, end))
def search_and_increment(target_numbers, source_numbers, original_numbers, start, mod):
    target_set = set(target_numbers)
    increment = 0
    while True:
        increment += 1
        incremented_numbers = [(num + increment) % mod for num in source_numbers]
        common_numbers = target_set.intersection(incremented_numbers)
        if common_numbers:
            matching_number = common_numbers.pop()
            corresponding_element_index = incremented_numbers.index(matching_number)
            corresponding_element_10 = source_numbers[corresponding_element_index]
            corresponding_original_number = original_numbers[corresponding_element_index]
            difference = corresponding_original_number - start
            print(f"Difference: {increment}")
            print(f"Multiple of 10: {corresponding_original_number}")
            print(f"Add to Input: {difference}")
            return
def main():
    start = int(input("Enter the number: "))
    mod = 115792089237316195423570985008687907852837564279074904382605163141518161494337
    numbers_9, numbers_10, original_numbers = generate_numbers(start, mod)
    search_and_increment(numbers_9, numbers_10, original_numbers, start, mod)
if __name__ == "__main__":
    main()