def longest_ones_bitwise(n):
    if isinstance(n, str): #checks if input is string
        n = int(n, 2)

    max_count = 0
    current_count = 0

    while n > 0:
        if n & 1: #checks if last binary is 1
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0 

        n >>= 1

    return max_count


binary_input = input("Enter a binary number: ").strip() #deletes whitespace
print("Longest sequence of consecutive 1s:", longest_ones_bitwise(binary_input))
