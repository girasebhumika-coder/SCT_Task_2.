from PIL import Image
import random
import os

def encrypt_image(image_path, output_path, key=123, swap_pixels=True):
    # Load image
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    width, height = img.size
# Encrypt each pixel using XOR
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (
                r ^ key,
                g ^ key,
                b ^ key
            )

    # Optional: Swap random pixels
    if swap_pixels:
        for _ in range(1000):  # Number of swaps
            x1, y1 = random.randint(0, width - 1), random.randint(0, height - 1)
            x2, y2 = random.randint(0, width - 1), random.randint(0, height - 1)
            pixels[x1, y1], pixels[x2, y2] = pixels[x2, y2], pixels[x1, y1]

    # Save result
    img.save(output_path)
    print(f"Image saved to {output_path}")

# 🔐 Encrypt the image
encrypt_image("original.jpg", "encrypted.jpg", key=77)

# 🔓 Decrypt the image (use same key, disable swapping)
encrypt_image("encrypted.jpg", "decrypted.jpg", key=77, swap_pixels=False)