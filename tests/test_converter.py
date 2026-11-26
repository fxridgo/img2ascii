from email.mime import image

import pytest

from image_to_ascii.converter import convert_image, pixel_to_ascii, convert_row, convert_image, resize_image, grayscale_image, process_image, load_image, convert_file
from PIL import Image
from pathlib import Path
from PIL import Image, UnidentifiedImageError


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

def test_process_image():
    # Create a simple 3x3 grayscale image for testing
    test_image = Image.new('L', (3, 3))
    test_image.putdata([0, 128, 255,
                        255, 128, 0,
                        0, 128, 255])

    # Resize the image to a new width
    new_width = 2

    # Convert the resized image to ASCII art
    ascii_art = process_image(test_image, new_width)

    # Check the output type and content
    assert isinstance(ascii_art, str), "The output should be a string."
    ascii_lines = ascii_art.split('\n')
    assert len(ascii_lines) == 1, "The number of lines in ASCII art should match the resized image height."
    # check that the ASCII art contains only valid ASCII characters
    valid_ascii_chars = set("@%#*+=-:. ")
    for line in ascii_lines:
        for char in line:
            assert char in valid_ascii_chars, f"Invalid ASCII character '{char}' found in the output."
    # RGB input test
    rgb_image = Image.new('RGB', (3, 3), color='green')
    ascii_art_rgb = process_image(rgb_image, new_width)
    assert isinstance(ascii_art_rgb, str), "The output should be a string for RGB input."
    # RGBA input test
    rgba_image = Image.new('RGBA', (3, 3), color='blue')
    ascii_art_rgba = process_image(rgba_image, new_width)
    assert isinstance(ascii_art_rgba, str), "The output should be a string for RGBA input."

@pytest.mark.parametrize("extension, image_format", [("jpg", "JPEG"), ("png", "PNG"), ("bmp", "BMP"),])

def test_load_image_vaild_formats(tmp_path, extension, image_format):
    #create a temporary image
    original_image = Image.new("RGB", (4, 3), color="red")
    image_path = tmp_path / f"example.{extension}"
    original_image.save(image_path, format=image_format)

    #load the image using a path object
    image = load_image(image_path)

    assert isinstance(image, Image.Image)
    assert image.size == (4, 3)
    assert image.mode == "RGB"

def test_load_image_with_string_path(tmp_path):
    original_image = Image.new("RGB", (4, 3), color="blue")
    image_path = tmp_path / "example.png"
    original_image.save(image_path)

    image = load_image(str(image_path))

    assert isinstance(image, Image.Image)
    assert image.size == (4, 3)


def test_load_image_nonexistent_file(tmp_path):
    image_path = tmp_path / "nonexistent.png"

    with pytest.raises(FileNotFoundError):
        load_image(image_path)


def test_load_image_invalid_file(tmp_path):
    invalid_file = tmp_path / "invalid_image.txt"
    invalid_file.write_text("This is not an image.")

    with pytest.raises(UnidentifiedImageError):
        load_image(invalid_file)


@pytest.mark.parametrize("mode,color",[("RGB", "red"), ("RGBA", "blue"),])

def test_convert_file_valid_images(tmp_path, mode, color):
    # Create a temporary image
    original_image = Image.new(mode, (8, 6), color=color)
    image_path = tmp_path / "test_image.png"
    original_image.save(image_path)

    # Convert the image file to ASCII
    new_width = 4
    ascii_art = convert_file(image_path, new_width)

    # Verify output type
    assert isinstance(ascii_art, str)

    # Verify output dimensions
    ascii_lines = ascii_art.split("\n")
    assert len(ascii_lines) == 1
    assert all(len(line) == new_width for line in ascii_lines)


def test_convert_file_nonexistent_file(tmp_path):
    image_path = tmp_path / "nonexistent.png"

    with pytest.raises(FileNotFoundError):
        convert_file(image_path, 4)


def test_convert_file_invalid_image(tmp_path):
    invalid_file = tmp_path / "invalid.txt"
    invalid_file.write_text("This is not an image.")

    with pytest.raises(UnidentifiedImageError):
        convert_file(invalid_file, 4)

