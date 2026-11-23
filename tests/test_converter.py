from image_to_ascii.converter import convert_image, pixel_to_ascii, convert_row, convert_image
from PIL import Image


def test_pixel_to_ascii():
    # Test the function with various brightness values
    test_values = [0, 25, 50, 100, 150, 200, 225, 255]

    for brightness in test_values:
        character = pixel_to_ascii(brightness)
        print(f"Brightness: {brightness}, ASCII Character: '{repr(character)}'")

def test_convert_row():
    # Test the convert_row function with a sample row of brightness values
    sample_row = [0, 64, 128, 192, 255]
    ascii_row = convert_row(sample_row)
    print(f"Sample Row: {sample_row}, ASCII Row: '{ascii_row}'")

def test_convert_image():
    # Create a simple 5x5 grayscale image for testing
    test_image = Image.new('L', (5, 5))
    test_image.putdata([0, 64, 128, 192, 255,
                        255, 192, 128, 64, 0,
                        0, 64, 128, 192, 255,
                        255, 192, 128, 64, 0,
                        0, 64, 128, 192, 255])

    ascii_art = convert_image(test_image)
    # test return type
    assert isinstance(ascii_art, str), "The output should be a string."
    # split the ASCII art into lines and check the number of lines
    ascii_lines = ascii_art.split('\n')
    #test image height
    assert len(ascii_lines) == 5
    #test the acutal pixel to character conversion
    expected_first_row = ''.join(pixel_to_ascii(brightness) for brightness in [0, 64, 128, 192, 255])
    assert ascii_lines[0] == expected_first_row
    #test row order and conversion
    expected_second_row = ''.join(pixel_to_ascii(brightness) for brightness in [255, 192, 128, 64, 0])
    assert ascii_lines[1] == expected_second_row