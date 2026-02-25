def remove_odd_numbers(original_list):
    even_numbers = []
    
    for num in original_list:
        if num % 2 == 0:
            even_numbers.append(num)
            
    return even_numbers

def main():
    test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 22]
    filtered_list = remove_odd_numbers(test_list)
    print(f"Original list: {test_list}")
    print(f"Cut-down list (even only): {filtered_list}")

if __name__ == "__main__":
    main()