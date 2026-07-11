def caesar_cipher(text, shift, mode='encrypt'):
    """
    Encrypts or decrypts text using the Caesar Cipher algorithm.
    
    Parameters:
    text (str): The message to process
    shift (int): The shift value
    mode (str): 'encrypt' or 'decrypt'
    
    Returns:
    str: The processed text
    """
    if mode == 'decrypt':
        shift = -shift  # Reverse the shift for decryption
    
    result = []
    
    for char in text:
        if char.isupper():
            # Shift within uppercase A-Z range
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            # Shift within lowercase a-z range
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            # Leave non-alphabet characters unchanged (spaces, numbers, punctuation)
            result.append(char)
    
    return ''.join(result)


def main():
    print("=== Caesar Cipher Program ===")
    print("1. Encrypt")
    print("2. Decrypt")
    
    choice = input("Choose an option (1 or 2): ").strip()
    message = input("Enter your message: ")
    
    try:
        shift = int(input("Enter the shift value (integer): "))
    except ValueError:
        print("Invalid shift value. Please enter an integer.")
        return
    
    if choice == '1':
        encrypted = caesar_cipher(message, shift, mode='encrypt')
        print(f"\nEncrypted message: {encrypted}")
    elif choice == '2':
        decrypted = caesar_cipher(message, shift, mode='decrypt')
        print(f"\nDecrypted message: {decrypted}")
    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()