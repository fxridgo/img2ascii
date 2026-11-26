# Image to ASCII Converter

A command-line application written in Python that converts images into ASCII art. It processes images by resizing and converting them to grayscale, then maps pixel brightness values to ASCII characters to generate a text-based representation of the original image.

## Features

- Convert images into ASCII art.
- Resize images while maintaining their aspect ratio.
- Convert images to grayscale before processing.
- Preview generated ASCII art directly in the terminal.
- Export ASCII art to `.txt` files.
- Customize the output width through command-line arguments.
- Support common image formats through Pillow.

## Requirements

- Python 3.14+
- Pillow 13.0.0

## Installation

Clone the repository:

```bash
git clone https://github.com/Faridum/img2ascii.git
cd img2ascii
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

The application accepts an image path as a required positional argument.

### Preview ASCII art in the terminal

```bash
PYTHONPATH=src python main.py ./examples/example_image.jpg
```

### Customize output width

```bash
PYTHONPATH=src python main.py ./examples/example_image.jpg --width 100
```

The default output width is `80` characters.

### Save ASCII art to a text file

```bash
PYTHONPATH=src python main.py ./examples/example_image.jpg --output result.txt
```

### Customize width and save the result

```bash
PYTHONPATH=src python main.py ./examples/example_image.jpg --width 120 --output result.txt
```

## Command-Line Arguments

| Argument | Required | Default | Description |
|---|---|---|---|
| `image_path` | Yes | — | Path to the input image |
| `--width` | No | `80` | Desired ASCII output width |
| `--output` | No | `None` | Destination text file for the generated ASCII art |

Use `--help` to display the available arguments:

```bash
PYTHONPATH=src python main.py --help
```

## Project Structure

```text
img2ascii/
├── main.py
├── README.md
├── requirements.txt
├── pytest.ini
├── .gitignore
├── src/
│   └── image_to_ascii/
│       ├── __init__.py
│       └── converter.py
├── tests/
│   └── test_converter.py
└── examples/
    └── example_image.jpg
```

## How It Works

The conversion pipeline consists of the following steps:

1. **Load Image:** Open the input image using Pillow.
2. **Resize Image:** Adjust the image dimensions while maintaining its aspect ratio, with a correction for terminal character proportions.
3. **Grayscale Conversion:** Convert the image into grayscale to obtain brightness values.
4. **Pixel Mapping:** Map each pixel's brightness to a character from an ASCII gradient.
5. **Output:** Display the generated ASCII art in the terminal or save it to a text file.

## Technologies

- Python
- Pillow
- Argparse
- Pytest

## License

This project is intended for educational and personal development purposes.