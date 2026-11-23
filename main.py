from PIL import Image


with Image.open("examples/example_image.jpg") as img:
    width, height = img.size
    print(f"width: {width}, height: {height}")
    print(f"format: {img.format}, mode: {img.mode}")
    grayscale_img = img.convert("L")
    grayscale_img.save("examples/example_image_grayscale.jpg")

    x, y = 100, 0
    brightness = grayscale_img.getpixel((x, y))
    print(f"brightness at ({x}, {y}): {brightness}")



