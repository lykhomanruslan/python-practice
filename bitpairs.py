def pairs(s):
    ones = 0
    position_sum = 0
    result = 0

    for i in range(len(s)):
        if s[i] == "1":
            result += ones * i - position_sum

            ones += 1
            position_sum += i

    return result


if __name__ == "__main__":
    print(pairs("100101"))
    print(pairs("101"))
    print(pairs("100100111001"))
