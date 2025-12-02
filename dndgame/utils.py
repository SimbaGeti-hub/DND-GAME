"""Utility functions for user input validation.

This module provides helper functions to validate and sanitize user input,
ensuring the game doesn't crash from unexpected input.
"""

from typing import Optional


def get_valid_choice(
    prompt: str,
    valid_choices: list[str],
    error_message: Optional[str] = None
) -> str:
    """Get validated user input from a list of valid choices.
    
    Continuously prompts the user until they provide a valid choice.
    Input is automatically stripped and converted to lowercase.
    
    Args:
        prompt: The prompt to display to the user.
        valid_choices: List of valid choices (case-insensitive).
        error_message: Custom error message. If None, shows valid choices.
    
    Returns:
        The validated user choice (lowercase, stripped).
    
    Examples:
        >>> choice = get_valid_choice("Choose (a/b/c): ", ["a", "b", "c"])
        Choose (a/b/c): x
        Invalid choice. Please choose from: a, b, c
        Choose (a/b/c): b
        >>> print(choice)
        b
    """
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        
        if error_message:
            print(error_message)
        else:
            print(f"Invalid choice. Please choose from: {', '.join(valid_choices)}")


def get_valid_integer(
    prompt: str,
    min_value: Optional[int] = None,
    max_value: Optional[int] = None,
    error_message: Optional[str] = None
) -> int:
    """Get validated integer input from the user.
    
    Continuously prompts until the user provides a valid integer
    within the specified range (if provided).
    
    Args:
        prompt: The prompt to display to the user.
        min_value: Minimum acceptable value (inclusive), or None for no minimum.
        max_value: Maximum acceptable value (inclusive), or None for no maximum.
        error_message: Custom error message for invalid input.
    
    Returns:
        The validated integer.
    
    Examples:
        >>> num = get_valid_integer("Enter a number (1-10): ", min_value=1, max_value=10)
        Enter a number (1-10): abc
        Please enter a valid number.
        Enter a number (1-10): 15
        Please enter a number between 1 and 10.
        Enter a number (1-10): 5
        >>> print(num)
        5
    """
    while True:
        try:
            value = int(input(prompt).strip())
            
            # Check range constraints
            if min_value is not None and value < min_value:
                if max_value is not None:
                    print(f"Please enter a number between {min_value} and {max_value}.")
                else:
                    print(f"Please enter a number at least {min_value}.")
                continue
            
            if max_value is not None and value > max_value:
                if min_value is not None:
                    print(f"Please enter a number between {min_value} and {max_value}.")
                else:
                    print(f"Please enter a number at most {max_value}.")
                continue
            
            return value
            
        except ValueError:
            if error_message:
                print(error_message)
            else:
                print("Please enter a valid number.")


def get_non_empty_string(
    prompt: str,
    min_length: int = 1,
    max_length: Optional[int] = None,
    error_message: Optional[str] = None
) -> str:
    """Get non-empty string input from the user.
    
    Continuously prompts until the user provides a non-empty string
    within the specified length constraints.
    
    Args:
        prompt: The prompt to display to the user.
        min_length: Minimum string length (default: 1).
        max_length: Maximum string length, or None for no maximum.
        error_message: Custom error message for invalid input.
    
    Returns:
        The validated string (stripped of leading/trailing whitespace).
    
    Examples:
        >>> name = get_non_empty_string("Enter your name: ")
        Enter your name:    
        Please enter a non-empty value.
        Enter your name: Jane
        >>> print(name)
        Jane
    """
    while True:
        value = input(prompt).strip()
        
        if len(value) < min_length:
            if error_message:
                print(error_message)
            elif min_length == 1:
                print("Please enter a non-empty value.")
            else:
                print(f"Please enter at least {min_length} characters.")
            continue
        
        if max_length is not None and len(value) > max_length:
            print(f"Please enter at most {max_length} characters.")
            continue
        
        return value


def get_yes_no(prompt: str, default: Optional[bool] = None) -> bool:
    """Get yes/no confirmation from the user.
    
    Accepts variations like y/n, yes/no, Y/N (case-insensitive).
    
    Args:
        prompt: The prompt to display to the user.
        default: Default value if user just presses Enter, or None to require input.
    
    Returns:
        True for yes, False for no.
    
    Examples:
        >>> confirmed = get_yes_no("Continue? (y/n): ")
        Continue? (y/n): maybe
        Please enter 'y' or 'n'.
        Continue? (y/n): y
        >>> print(confirmed)
        True
    """
    yes_choices = ["y", "yes"]
    no_choices = ["n", "no"]
    
    while True:
        response = input(prompt).strip().lower()
        
        # Handle default
        if response == "" and default is not None:
            return default
        
        if response in yes_choices:
            return True
        if response in no_choices:
            return False
        
        print("Please enter 'y' or 'n'.")