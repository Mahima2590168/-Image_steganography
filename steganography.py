from PIL import Image
import os

# ---------- ENCODE FUNCTION ----------
def encode_image(image_path, message, output_path):
    # Check if input image exists
    if not os.path.exists(image_path):
        print(f"⚠️ Error: The file '{image_path}' was not found!")
        print("➡️ Make sure the image is in the same folder as this Python file or give full path.")
        return

    img = Image.open(image_path)
    encoded = img.copy()
    width, height = img.size

    # Add a delimiter to mark the end of the message
    message += "###"
    binary_msg = ''.join(format(ord(char), '08b') for char in message)
    data_index = 0

    for y in range(height):
        for x in range(width):
            pixel = list(img.getpixel((x, y)))
            for n in range(3):  # For R, G, B
                if data_index < len(binary_msg):
                    pixel[n] = pixel[n] & ~1 | int(binary_msg[data_index])
                    data_index += 1
            encoded.putpixel((x, y), tuple(pixel))
            if data_index >= len(binary_msg):
                encoded.save(output_path)
                print("✅ Message encoded and saved as:", output_path)
                return

    print("⚠️ Warning: Message was too long for this image!")


# ---------- DECODE FUNCTION ----------
def decode_image(image_path):
    if not os.path.exists(image_path):
        print(f"⚠️ Error: The file '{image_path}' was not found!")
        return

    img = Image.open(image_path)
    binary_data = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = list(img.getpixel((x, y)))
            for n in range(3):
                binary_data += str(pixel[n] & 1)

    # Split binary string into bytes and convert to text
    message = ""
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i+8]
        if len(byte) < 8:
            continue
        char = chr(int(byte, 2))
        message += char
        if message[-3:] == "###":  # Stop at delimiter
            break

    print("🔍 Hidden Message:", message[:-3])


# ---------- EXAMPLE USAGE ----------
# Use full paths (recommended) to avoid confusion
encode_image(
    r"C:\Users\Manya Mishra\Downloads\Image_steganography\input.png",
    "Hi! This the picture of Levi Ackerman from anime named Attack on Titan.",
    r"C:\Users\Manya Mishra\Downloads\Image_steganography\encoded.png"
)

decode_image(
    r"C:\Users\Manya Mishra\Downloads\Image_steganography\encoded.png"
)
