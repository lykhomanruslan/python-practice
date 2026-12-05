def sales(cars, customers):
    cars = sorted(cars)
    customers = sorted(customers)

    i = 0
    for budget in customers:
        if i < len(cars) and cars[i] <= budget:
            i += 1

    return i


if __name__ == "__main__":
    print(sales([20, 10, 15, 26], [11, 25, 15]))
    print(sales([13, 7, 2, 3, 12, 4, 19], [3, 25, 16, 14]))
    print(sales([24, 6, 20, 21, 12, 5], [25, 1, 24, 15]))
    print(sales([14, 9, 10, 15, 18, 20], [24, 17, 9, 22, 12, 4]))
