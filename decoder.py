def caesar_cipher(text, shift, mode):
    """
    Encrypts or decrypts a message using a Caesar cipher.

    Args:
        text (str): The message to process.
        shift (int): The number of positions to shift each letter.
        mode (str): 'encrypt' or 'decrypt'.

    Returns:
        str: The processed message.
    """
    result = ""
    for char in text:
        # Handle uppercase letters
        if 'A' <= char <= 'Z':
            start = ord('A')
            char_ord = ord(char)
            if mode == 'encrypt':
                new_char_ord = (char_ord - start + shift) % 26 + start
            elif mode == 'decrypt':
                new_char_ord = (char_ord - start - shift) % 26 + start
            result += chr(new_char_ord)
        # Handle lowercase letters
        elif 'a' <= char <= 'z':
            start = ord('a')
            char_ord = ord(char)
            if mode == 'encrypt':
                new_char_ord = (char_ord - start + shift) % 26 + start
            elif mode == 'decrypt':
                new_char_ord = (char_ord - start - shift) % 26 + start
            result += chr(new_char_ord)
        # Handle non-alphabetic characters (leave unchanged)
        else:
            result += char
    return result

def main():
    print("Caesar Cipher Encoder/Decoder")
    print("-" * 30)

    while True:
        choice = input("Enter 'e' to encrypt, 'd' to decrypt, or 'q' to quit: ").lower()
        if choice == 'q':
            break
        elif choice not in ('e', 'd'):
            print("Invalid choice. Please try again.")
            continue

        mode = 'encrypt' if choice == 'e' else 'decrypt'
        message = input(f"Enter the message to {mode}: ")
        try:
            shift = int(input("Enter the shift number (an integer): "))
        except ValueError:
            print("Invalid shift number. Please enter an integer.")
            continue

        processed_message = caesar_cipher(message, shift, mode)
        print(f"Result: {processed_message}\n")

if __name__ == "__main__":
    main()
