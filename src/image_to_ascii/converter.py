from tkinter import Image
from PIL import Image


def pixel_to_ascii(brightness: int) -> str:
    """
    Convert a pixel's brightness to an ASCII character.

    Args:
        brightness (int): The brightness value of the pixel (0-255).

    Returns:
        str: The corresponding ASCII character.
    """
    ascii_chars = "@%#*+=-:. "
    num_chars = len(ascii_chars)
    index = int((brightness / 255) * (num_chars - 1))
    return ascii_chars[index]

def convert_row(row: list[int]) -> str:
    """
    Convert a row of pixel brightness values to a string of ASCII characters.

    Args:
        row (list[int]): A list of brightness values for a row of pixels.

    Returns:
        str: A string of ASCII characters representing the row.
    """
    return ''.join(pixel_to_ascii(brightness) for brightness in row)

def convert_image(image: Image.Image) -> str:
    ascii_art = []
    for row in range(image.height):
        brightness_row = [image.getpixel((col, row)) for col in range(image.width)]
        ascii_row = convert_row(brightness_row)
        ascii_art.append(ascii_row)
    return '\n'.join(ascii_art)

def resize_image(image: Image.Image, new_width: int) -> Image.Image:
    """
    Resize the image while maintaining the aspect ratio.

    Args:
        image (Image.Image): The input image to be resized.
        new_width (int): The desired width of the resized image.

    Returns:
        Image.Image: The resized image.
    """
    width, height = image.size

    if isinstance(new_width, bool) or not isinstance(new_width, int):
        raise TypeError("New width must be an integer.")
    if new_width <= 0:
        raise ValueError("New width must be a positive integer.")
    if height <= 0 or width <= 0:
        raise ValueError("Image dimensions must be positive integers.")

    new_height = max(1, int(height / width * new_width * 0.5))
    
    resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS) # Use LANCZOS for high-quality downsampling

    return resized_image

def grayscale_image(image: Image.Image) -> Image.Image:
    """
    Convert the image to grayscale.

    Args:
        image (Image.Image): The input image to be converted.

    Returns:
        Image.Image: The grayscale image.
    """
    return image.convert("L")