# ASCII Art Generator

Convert images to ASCII art OR convert text to ASCII art banners!

A fun Python toolkit to create beautiful ASCII art from images and text. Perfect for terminal art, README decorations, or just having fun!

## Quick Features

- 🖼️ **Image to ASCII**: Convert any image to beautiful ASCII art
- 📝 **Text to ASCII**: 100+ fonts for creative text banners
- 💾 **Export Options**: Save to files or display in terminal
- ⚙️ **Customizable**: Adjust width, fonts, and more

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Image to ASCII Art

```bash
# Basic usage
python ascii_generator.py image.jpg

# With custom width
python ascii_generator.py image.jpg -w 150

# Save to file
python ascii_generator.py image.jpg -o output.txt
```

### Text to ASCII Art

```bash
# Basic usage
python text_to_ascii.py "Hello"

# With specific font
python text_to_ascii.py "Hello" -f slant

# Preview multiple fonts
python text_to_ascii.py "Hello" -p

# List all fonts
python text_to_ascii.py -l

# Save to file
python text_to_ascii.py "Hello" -o banner.txt
```

## Documentation

For detailed instructions, see [USER_MANUAL.md](USER_MANUAL.md)

Popular fonts to try: `standard`, `slant`, `banner`, `big`, `block`, `bubble`, `digital`, `isometric1`, `letters`, `alligator`

## Examples

### Image to ASCII

```bash
python ascii_generator.py rose.jpg -w 100
```

### Text to ASCII

```bash
python text_to_ascii.py "HELLO WORLD" -f banner
```

## Tips

- **Images**: Use high-contrast photos for best results
- **Width**: 50-80 for detailed images, 100-150 for simple ones
- **Fonts**: Use `-p` flag to preview before saving

## Troubleshooting

See [USER_MANUAL.md](USER_MANUAL.md#troubleshooting) for common issues.

## License

MIT License - Feel free to use and modify!
