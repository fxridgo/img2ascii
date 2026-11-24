from email.mime import image

from image_to_ascii.converter import convert_image, pixel_to_ascii, convert_row, convert_image, resize_image, grayscale_image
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

def test_resize_image():
    # Create a simple 4x4 grayscale image for testing
    test_image = Image.new('L', (4, 4))
    test_image.putdata([0, 64, 128, 192,
                        255, 192, 128, 64,
                        0, 64, 128, 192,
                        255, 192, 128, 64])

    new_width = 2
    resized_image = resize_image(test_image, new_width)
    # Check the new dimensions
    assert resized_image.width == new_width
    expected_height = max(1, int(test_image.height / test_image.width * new_width * 0.5))
    assert resized_image.height == expected_height

    assert isinstance(resized_image, Image.Image), "The output should be a PIL Image object."
    assert resized_image.size == (new_width, expected_height), "The resized image dimensions are incorrect."
    assert resized_image.mode == 'L', "The resized image mode should be 'L' (grayscale)."

    original_size = test_image.size
    assert test_image.size == original_size, "The original image size should remain unchanged."

def test_grayscale_image():
    # Create an RGB image
    rgb_image = Image.new('RGB', (4, 4), color='red')
    grayscale_rgb = grayscale_image(rgb_image)

    # Create an RGBA image
    rgba_image = Image.new('RGBA', (4, 4), color='blue')
    grayscale_rgba = grayscale_image(rgba_image)

    # Test RGB conversion
    assert grayscale_rgb.mode == 'L'
    assert isinstance(grayscale_rgb, Image.Image)
    assert grayscale_rgb.size == (4, 4)

    # Test RGBA conversion
    assert grayscale_rgba.mode == 'L'
    assert isinstance(grayscale_rgba, Image.Image)
    assert grayscale_rgba.size == (4, 4)

    # Test original images remain unchanged
    assert rgb_image.mode == 'RGB'
    assert rgba_image.mode == 'RGBA'
    assert rgb_image.size == (4, 4)
    assert rgba_image.size == (4, 4)