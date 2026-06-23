from PIL import Image

def encode():
    image = Image.open(input("Enter image name: "))
    text = input("Enter secret message: ") + "#"

    data = ''.join(format(ord(i), '08b') for i in text)

    pixels = image.load()
    width, height = image.size

    index = 0

    for y in range(height):
        for x in range(width):
            if index < len(data):
                r, g, b = pixels[x, y]

                r = (r & 254) | int(data[index])
                index += 1

                pixels[x, y] = (r, g, b)

    image.save("encoded.png")
    print("Message hidden in encoded.png")

def decode():
    image = Image.open(input("Enter encoded image name: "))

    pixels = image.load()
    width, height = image.size

    binary = ""

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            binary += str(r & 1)

    message = ""

    for i in range(0, len(binary), 8):
        char = chr(int(binary[i:i+8], 2))
        if char == "#":
            break
        message += char

    print("Hidden Message:", message)

print("1. Encode")
print("2. Decode")

choice = int(input("Enter choice: "))

if choice == 1:
    encode()
elif choice == 2:
    decode()
else:
    print("Invalid choice")
