def caesar_cipher(text, shift, mode):

    result = ""

    # Reverse the shift for decryption
    if mode == "decrypt":
        shift = -shift

    for char in text:

        # Check uppercase letters
        if char.isupper():

            new_char = chr(
                (ord(char) - ord('A') + shift) % 26
                + ord('A')
            )

            result += new_char

        # Check lowercase letters
        elif char.islower():

            new_char = chr(
                (ord(char) - ord('a') + shift) % 26
                + ord('a')
            )

            result += new_char

        # Preserve spaces, numbers and symbols
        else:
            result += char

    return result


# Main program
print("====================================")
print("     CAESAR CIPHER TOOL")
print("====================================")

while True:

    print("\n1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        message = input("Enter message: ")
        shift = int(input("Enter shift value: "))

        encrypted = caesar_cipher(
            message, shift, "encrypt"
        )

        print("\nEncrypted Message:", encrypted)

    elif choice == "2":

        message = input("Enter encrypted message: ")
        shift = int(input("Enter shift value: "))

        decrypted = caesar_cipher(
            message, shift, "decrypt"
        )

        print("\nDecrypted Message:", decrypted)

    elif choice == "3":

        print("\nThank you for using Caesar Cipher!")
        break

    else:

        print("\nInvalid choice! Please try again.")