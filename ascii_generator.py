from PIL import Image
import argparse

# ASCII characters from darkest to lightest
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    """Resize image while maintaining aspect ratio"""
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.55)  # 0.55 to adjust for character height
    return image.resize((new_width, new_height))

def grayscale_image(image):
    """Convert image to grayscale"""
    return image.convert("L")

def pixels_to_ascii(image):
    """Map each pixel to an ASCII character based on brightness"""
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        ascii_str += ASCII_CHARS[pixel // 25]  # Map 0-255 to 0-10
    return ascii_str

def convert_image_to_ascii(image_path, new_width=100):
    """Main function to convert image to ASCII art"""
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Unable to open image: {e}")
        return None
    
    # Process the image
    image = resize_image(image, new_width)
    image = grayscale_image(image)
    
    # Convert to ASCII
    ascii_str = pixels_to_ascii(image)
    
    # Format into lines
    img_width = image.width
    ascii_str_len = len(ascii_str)
    ascii_img = ""
    
    for i in range(0, ascii_str_len, img_width):
        ascii_img += ascii_str[i:i+img_width] + "\n"
    
    return ascii_img

def save_ascii_art(ascii_art, output_file):
    """Save ASCII art to a text file"""
    with open(output_file, "w") as f:
        f.write(ascii_art)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert an image to ASCII art")
    parser.add_argument("image", help="Path to the image file")
    parser.add_argument("-w", "--width", type=int, default=100, help="Width of ASCII art (default: 100)")
    parser.add_argument("-o", "--output", help="Output file (optional, prints to console if not specified)")
    
    args = parser.parse_args()
    
    # Convert image to ASCII
    ascii_art = convert_image_to_ascii(args.image, args.width)
    
    if ascii_art:
        # Save or print
        if args.output:
            save_ascii_art(ascii_art, args.output)
            print(f"ASCII art saved to {args.output}")
        else:
            print(ascii_art)
