

def calculate_area(side_length):
    """
    Calculate the area of a square.
    Formula: area = side_length * side_length
    """
    return side_length * side_length

def calculate_perimeter(side_length):
    """
    Calculate the perimeter of a square.
    Formula: perimeter = 4 * side_length
    """
    return 4 * side_length

def main():
    """
    Main function to get user input and display results.
    """
    # Ask the user for the side length
    side_length = float(input("Enter the side length of the square: "))
    
    # Calculate area and perimeter using functions
    area = calculate_area(side_length)
    perimeter = calculate_perimeter(side_length)
    
    # Display the results
    print(f"\nSquare with side length {side_length}:")
    print(f"Area: {area:.2f} square units")
    print(f"Perimeter: {perimeter:.2f} units")

# Call the main function to run the program
if __name__ == "__main__":
    main()
