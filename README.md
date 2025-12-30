# ASCII Art Generator

Convert images to ASCII art OR convert text to ASCII art banners!

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic usage (print to console):
```bash
python ascii_generator.py path/to/your/image.jpg
```

### Custom width:
```bash
python ascii_generator.py path/to/your/image.jpg -w 150
```

### Save to file:
```bash
python ascii_generator.py path/to/your/image.jpg -o output.txt
```

### Both custom width and save:
```bash
python ascii_generator.py path/to/your/image.jpg -w 150 -o output.txt
```

## Tips

- Smaller width (50-80) works better for detailed images
- Larger width (100-150) works for simpler images
- Try different images to see what looks best!
- Photos with good contrast work better than low-contrast images

## How it works

### Image to ASCII (ascii_generator.py)
1. Loads an image using PIL/Pillow
2. Resizes it to the specified width
3. Converts to grayscale
4. Maps each pixel's brightness to an ASCII character
5. Outputs or saves the result

### Text to ASCII (text_to_ascii.py)

**Basic usage:**
```bash
python text_to_ascii.py "Hello World"
```

**With different font:**
```bash
python text_to_ascii.py "Hello" -f slant
```

**Preview in multiple fonts:**
```bash
python text_to_ascii.py "Hello" -p
```

**List all available fonts:**
```bash
python text_to_ascii.py -l
```

**Save to file:**
```bash
python text_to_ascii.py "Hello" -o banner.txt
```
