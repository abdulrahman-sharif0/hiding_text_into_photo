from PIL import Image


def hide_message():
    image_path = input("Enter image path: ")
    message = input("Enter message to hide: ")

    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    message_bytes = message.encode("utf-8")
    message_bits = "".join(format(byte, "08b") for byte in message_bytes)

    # First 32 bits store the message length
    data = format(len(message_bytes), "032b") + message_bits

    if len(data) > len(pixels) * 3:
        print("Error: Message is too large for this image.")
        return

    new_pixels = []
    bit = 0

    for r, g, b in pixels:
        colors = [r, g, b]

        for i in range(3):
            if bit < len(data):
                colors[i] = (colors[i] & 254) | int(data[bit])
                bit += 1

        new_pixels.append(tuple(colors))

    img.putdata(new_pixels)
    img.save("stego_image.png")

    print("Message hidden successfully!")
    print("Saved as stego_image.png")


hide_message()
