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