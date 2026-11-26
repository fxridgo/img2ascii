import argparse
from image_to_ascii.converter import convert_file

# create an ArgumentParser
parser = argparse.ArgumentParser(description="Convert images into ASCII art")
parser.add_argument("image_path", help="Path to the input image.")
parser.add_argument("--width", type=int, default=80, help="Output width in characters (default: 80).")
parser.add_argument("--output", default=None, help="save ASCII art to a file.")

args = parser.parse_args()
ascii_art = convert_file(args.image_path, args.width)

if args.output:
    with open(args.output, "w", encoding="utf-8") as file:
        file.write(ascii_art)

    print(f"ASCII art saved to {args.output}")

else:
    print(ascii_art)

