characters = ['é', '进']

for char in characters:
    encoded = char.encode('utf-8')

    print("Character:", char)
    print("UTF-8 Binary:",
          ' '.join(format(b, '08b') for b in encoded))
    print("UTF-8 Hex:", encoded.hex(' ').upper())
    print()