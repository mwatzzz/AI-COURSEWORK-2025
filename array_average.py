# Program to input 5 values into an array and calculate their average

def main():
    """
    Main function to input 5 values and calculate their average.
    """
    # Initialize an empty list (array) to store values
    values = []
    
    # Use a loop to input 5 values
    print("Enter 5 values:")
    for i in range(5):
        while True:
            try:
                value = float(input(f"Enter value {i + 1}: "))
                values.append(value)
                break
            except ValueError:
                print("Invalid input! Please enter a valid number.")
    
    # Calculate the average
    if len(values) > 0:
        average = sum(values) / len(values)
        
        # Display the values and average
        print(f"\nValues entered: {values}")
        print(f"Average of the values: {average:.2f}")
    else:
        print("No values entered!")

# Call the main function to run the program
if __name__ == "__main__":
    main()
