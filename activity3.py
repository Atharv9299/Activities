def print_mirrored_right_triangle(rows):
    """
    Prints a mirrored right-angled triangle pattern of stars.

    Args:
        rows (int): The number of rows for the triangle.
    """
    for i in range(1, rows + 1):
        # Print leading spaces
        for _ in range(rows - i):
            print(" ", end="")
        # Print stars
        for _ in range(i):
            print("*", end="")
        print()  # Move to the next line

# Get input from the user
num_rows = int(input("Enter the number of rows for the mirrored right-angled triangle: "))

# Call the function to print the pattern
print_mirrored_right_triangle(num_rows)