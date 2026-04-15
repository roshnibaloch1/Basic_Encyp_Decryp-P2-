def caesar_encrypt(plaintext: str, shift: int) -> str:
    ciphertext = []
    for ch in plaintext:
        if ch.isalpha():
            base = 'A' if ch.isupper() else 'a'
            shifted = chr((ord(ch) - ord(base) + shift) % 26 + ord(base))
            ciphertext.append(shifted)
        else:
            ciphertext.append(ch)
    return ''.join(ciphertext)


def caesar_decrypt(ciphertext: str, shift: int) -> str:
    return caesar_encrypt(ciphertext, -shift)


def get_shift_key() -> int:
    while True:
        try:
            shift = int(input('Enter a shift key (0-25): ').strip())
            if 0 <= shift <= 25:
                return shift
            print('Please enter a number between 0 and 25.')
        except ValueError:
            print('Invalid input. Enter a whole number.')


def main() -> None:
    print('=== Basic Encryption & Decryption ===')
    plaintext = input('Enter the text to encrypt: ')
    shift = get_shift_key()

    encrypted = caesar_encrypt(plaintext, shift)
    decrypted = caesar_decrypt(encrypted, shift)

    print('\n--- Results ---')
    print(f'Original text:  {plaintext}')
    print(f'Shift key:      {shift}')
    print(f'Encrypted text: {encrypted}')
    print(f'Decrypted text: {decrypted}')


if __name__ == '__main__':
    main()
