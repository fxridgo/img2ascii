from image_to_ascii.converter import pixel_to_ascii, convert_row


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