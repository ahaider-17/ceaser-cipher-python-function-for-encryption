def encrypt(text, shift):
    if shift < 1 or shift > 35:
        return "Shift must be between 1 and 35."

    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    shifted_chars = chars[shift:] + chars[:shift]

    table = str.maketrans(
        chars + chars.upper(),
        shifted_chars + shifted_chars.upper()
    )

    return text.translate(table)


plain_text = input("Enter text to encrypt: ")
shift = int(input("Enter key (1-35): "))

encrypted_text = encrypt(plain_text, shift)

print("\nEncrypted Text:", encrypted_text)
