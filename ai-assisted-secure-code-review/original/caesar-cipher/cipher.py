# Import string for character checks
# Define encode_message(message)
# result = ""
# For each char in message:
# If lowercase:
# Shift ASCII by 15, wrap with % 26
# Append shifted char
# Else if uppercase:
# Shift ASCII by 15, wrap with % 26
# Append shifted char
# Else:Append char unchanged
# Return result

# Define main()
# Ask user for input
# Call encode_message
# Print original and encoded message with labels

# Run main() if script executed


import string

def encode_message(message):
    """
    Encode a message using a 15-character shift.
    - Lowercase and uppercase letters are shifted.
    - Non-alphabetic characters remain unchanged.
    """
    result = ""  # Store the encoded message

    for char in message:
        if char in string.ascii_lowercase:
            # Shift lowercase letters
            shifted = (ord(char) - ord('a') + 15) % 26 + ord('a')
            result += chr(shifted)
        elif char in string.ascii_uppercase:
            # Shift uppercase letters
            shifted = (ord(char) - ord('A') + 15) % 26 + ord('A')
            result += chr(shifted)
        else:
            # Leave spaces, punctuation, and numbers unchanged
            result += char

    return result

def main():
    """
    Main function to handle user input and output.
    """
    message = input("Enter a message to encode: ")
    encoded_message = encode_message(message)

    # User-friendly output with labels
    print("\n" + "_" * 40)
    print("Original message: ", message)
    print("Encoded message : ", encoded_message)
    print("_" * 40)

if __name__ == "__main__":
    main()
