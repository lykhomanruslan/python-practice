def sum_of_list_recursive(numbers):
    if len(numbers)<=1:
        return numbers[-1]
    else:
        return numbers[0]+sum_of_list_recursive(numbers[1:])
