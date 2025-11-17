def decimal_to_binary(decimal_num):
    """
    Converts a decimal number to its binary representation.

    Args:
        decimal_num (int): The decimal number to convert.

    Returns:
        str: The binary representation of the decimal number as a string.
             Returns "0" if the input is 0.
    """
    if decimal_num == 0:
        return "0"

    binary_representation = ""
    temp_num = decimal_num

    while temp_num > 0:
        remainder = temp_num % 2
        binary_representation = str(remainder) + binary_representation
        temp_num //= 2  # Integer division

    return binary_representation

# Get input from the user
try:
    num = int(input("Enter a decimal number: "))
    if num < 0:
        print("Please enter a non-negative decimal number.")
    else:
        binary_result = decimal_to_binary(num)
        print(f"The decimal number {num} in binary is: {binary_result}")
except ValueError:
    print("Invalid input. Please enter an integer.")