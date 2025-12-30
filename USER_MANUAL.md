# ASCII Art Generator - User Manual

A fun Python toolkit to convert images and text into ASCII art. Perfect for creating banners, decorating terminal outputs, or just having fun with text!

---

## Table of Contents

1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [Features](#features)
4. [Image to ASCII Art](#image-to-ascii-art)
5. [Text to ASCII Art](#text-to-ascii-art)
6. [Examples](#examples)
7. [Troubleshooting](#troubleshooting)
8. [Tips & Tricks](#tips--tricks)

---

## Installation

### Requirements
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project:**
   ```
   git clone https://github.com/yourusername/ASCII-Art-Generator.git
   cd ASCII-Art-Generator
   ```

2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

   This installs:
   - `Pillow` (for image processing)
   - `pyfiglet` (for ASCII text art)

---

## Quick Start

### Convert an image to ASCII art:
```
python ascii_generator.py your_image.jpg
```

### Convert text to ASCII art:
```
python text_to_ascii.py "Hello World"
```

---

## Features

### Image to ASCII Art (`ascii_generator.py`)
✓ Convert any image (JPG, PNG, etc.) to ASCII art  
✓ Adjustable output width  
✓ Save to text file  
✓ Maintains aspect ratio  
✓ Automatic brightness-to-character mapping  

### Text to ASCII Art (`text_to_ascii.py`)
✓ 100+ font styles available  
✓ Preview text in multiple fonts  
✓ Save banners to files  
✓ List all available fonts  

---

## Image to ASCII Art

### Basic Usage

**Print to console:**
```
python ascii_generator.py path/to/image.jpg
```

**Specify output width (default is 100 characters):**
```
python ascii_generator.py image.jpg -w 80
python ascii_generator.py image.jpg --width 150
```

**Save to a file:**
```
python ascii_generator.py image.jpg -o output.txt
python ascii_generator.py image.jpg --output my_ascii_art.txt
```

**Combine options:**
```
python ascii_generator.py image.jpg -w 120 -o banner.txt
```

### ASCII Character Set

The tool uses these characters, ordered from darkest to lightest:
```
@ # S % ? * + ; : , .
```

Dark pixels get denser characters (`@`, `#`) while light pixels get lighter ones (`:`, `.`)

### Image Tips

- **Best results:** High contrast images (silhouettes, portraits, logos)
- **Avoid:** Low-contrast images, very detailed photos
- **Width 50-80:** Good for detailed images
- **Width 100-150:** Better for simple, bold images
- **Width 150+:** Works for very simple images or logos

---

## Text to ASCII Art

### Basic Usage

**Print to console:**
```
python text_to_ascii.py "Your Text Here"
```

**Use a different font:**
```
python text_to_ascii.py "Hello" -f slant
python text_to_ascii.py "Hello" --font banner
```

**Save to a file:**
```
python text_to_ascii.py "Hello" -o banner.txt
python text_to_ascii.py "Hello" --output my_banner.txt
```

**Preview text in multiple fonts:**
```
python text_to_ascii.py "Hello" -p
python text_to_ascii.py "Hello" --preview
```

**List all available fonts:**
```
python text_to_ascii.py -l
python text_to_ascii.py --list
```

### Available Fonts

Here are some popular fonts to try:

| Font Name | Style | Best For |
|-----------|-------|----------|
| `standard` | Classic | Default, clean look |
| `slant` | Italic | Stylish, elegant |
| `banner` | Block | Bold headers |
| `big` | Large | Big statements |
| `block` | Outline | Modern, geometric |
| `bubble` | Rounded | Friendly, playful |
| `digital` | Digital display | Tech, retro |
| `isometric1` | 3D | Depth, modern |
| `letters` | Grid pattern | Unique pattern |
| `alligator` | Decorative | Fancy, ornate |

For a complete list of all 100+ fonts, run:
```
python text_to_ascii.py -l
```

---

## Examples

### Example 1: Create a Banner

```
python text_to_ascii.py "WELCOME" -f banner
```

Output:
```
#       #
#       #
###### ######
#     # #
#     # #
```

### Example 2: Portrait to ASCII

```
python ascii_generator.py portrait.jpg -w 100 -o portrait_ascii.txt
```

Creates a text file with ASCII art of your portrait.

### Example 3: Fancy 3D Text

```
python text_to_ascii.py "CODE" -f isometric1
```

Output shows 3D-like text art.

### Example 4: Multiple Font Preview

```
python text_to_ascii.py "HELLO WORLD" -p
```

Shows the same text in 10 different fonts so you can pick your favorite.

---

## Troubleshooting

### Problem: `ModuleNotFoundError: No module named 'PIL'`

**Solution:** Install Pillow
```
pip install Pillow
```

### Problem: `ModuleNotFoundError: No module named 'pyfiglet'`

**Solution:** Install pyfiglet
```
pip install pyfiglet
```

### Problem: `FileNotFoundError: [Errno 2] No such file or directory: 'image.jpg'`

**Solution:** Make sure:
1. The image file exists in the current directory
2. You're spelling the filename correctly (case-sensitive on Linux/Mac)
3. The file is in a supported format (JPG, PNG, BMP, GIF, etc.)

### Problem: Image looks distorted or unrecognizable

**Solution:** Try adjusting the width:
- Too narrow? Increase with `-w 150`
- Too wide? Decrease with `-w 50`
- Different aspect ratio? Images with different dimensions may render differently

### Problem: Text ASCII art looks weird with certain characters

**Solution:** Try a different font:
```
python text_to_ascii.py "Your text" -f bubble
```

Some fonts render better in certain terminals.

---

## Tips & Tricks

### 1. Combine for Cool Effects
Create ASCII art and save a banner above it:
```
python text_to_ascii.py "GALLERY" -f banner -o gallery.txt
python ascii_generator.py image.jpg -w 100 >> gallery.txt
```

### 2. Use in README Files
Add ASCII art to GitHub README files for visual flair:
```
python text_to_ascii.py "My Project" -f slant -o project_header.txt
```

Then paste the contents into your README.md

### 3. Create Terminal Art
Use it to decorate your terminal:
```
python text_to_ascii.py "Welcome!" -f block
```

### 4. Batch Convert Multiple Images
On Linux/Mac:
```
for img in *.jpg; do
  python ascii_generator.py "$img" -w 100 -o "${img%.jpg}.txt"
done
```

On Windows (PowerShell):
```
Get-ChildItem *.jpg | ForEach-Object { python ascii_generator.py $_.Name -w 100 }
```

### 5. Export for Social Media
Save ASCII art as images or paste into tweets:
```
python text_to_ascii.py "EPIC" -f isometric1 -o epic_banner.txt
```

### 6. Create Custom Signatures
```
python text_to_ascii.py "~Your Name~" -f fancy_flow
```

Perfect for email signatures or documents!

---

## File Structure

```
ASCII Art Generator/
├── ascii_generator.py      # Image to ASCII converter
├── text_to_ascii.py         # Text to ASCII converter
├── requirements.txt         # Python dependencies
├── README.md               # Project overview
├── USER_MANUAL.md          # This file
└── example_images/         # Optional: sample images
    └── rose.jpg
```

---

## Performance Notes

- **Image processing:** Faster with smaller images and smaller widths
- **Large images:** May take a few seconds to process
- **Text rendering:** Instant, even with preview mode

For very large images (5000x5000+), consider resizing first with an image editor.

---

## FAQ

**Q: Can I use PNG files?**  
A: Yes! Any image format supported by Pillow works (JPG, PNG, GIF, BMP, etc.)

**Q: What if my terminal can't display the output properly?**  
A: Try saving to a file instead: `-o output.txt` and open in a text editor

**Q: Can I create colored ASCII art?**  
A: Not with this version, but you could pipe to `colorama` or similar libraries for future enhancement

**Q: How do I make the ASCII art bigger?**  
A: For images, decrease the width (smaller width = bigger characters). For text, use the `big`, `block`, or `isometric1` fonts.

**Q: Can I use Unicode characters instead of ASCII?**  
A: Yes! You could modify the script to use Unicode blocks and shades for smoother gradients.

---

## Support & Contributing

Found a bug? Have ideas? Feel free to:
- Open an issue on GitHub
- Submit a pull request with improvements
- Share your creations!

---

## License

This project is open source and available under the MIT License.

---

## Enjoy Creating!

Have fun making ASCII art! Share your creations online and tag us if you do something cool. 🎨
