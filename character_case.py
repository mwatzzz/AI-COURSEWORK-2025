# Program to determine if a character is uppercase or lowercase using functions

def is_uppercase(char):
    """
    Check if a character is uppercase.
    Returns True if uppercase, False otherwise.
    """
    return char.isupper()

def is_lowercase(char):
    """
    Check if a character is lowercase.
    Returns True if lowercase, False otherwise.
    """
    return char.islower()

def analyze_character(char):
    """
    Analyze a character and determine its case.
    Returns a string describing the character's case.
    """
    if len(char) != 1:
        return "Error: Please enter exactly one character."
    
    if char.isalpha():
        if char.isupper():
            return f"'{char}' is an uppercase letter."
        elif char.islower():
            return f"'{char}' is a lowercase letter."
    else:
        return f"'{char}' is not a letter."

def main():
    """
    Main function to get user input and display the character analysis.
    """
    # Ask the user for a character
    user_input = input("Enter a single character: ")
    
    # Analyze the character
    result = analyze_character(user_input)
    
    # Display the result
    print(result)
    
    # Additional detailed analysis if it's a letter
    if len(user_input) == 1 and user_input.isalpha():
        print(f"Uppercase check: {is_uppercase(user_input)}")
        print(f"Lowercase check: {is_lowercase(user_input)}")

# Call the main function to run the program
if __name__ == "__main__":
    main()
