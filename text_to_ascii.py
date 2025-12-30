import pyfiglet
import argparse

def text_to_ascii_art(text, font='standard'):
    """Convert text to ASCII art using specified font"""
    try:
        ascii_art = pyfiglet.figlet_format(text, font=font)
        return ascii_art
    except Exception as e:
        print(f"Error: {e}")
        return None

def list_fonts():
    """List all available fonts"""
    fonts = pyfiglet.FigletFont.getFonts()
    print(f"\nAvailable fonts ({len(fonts)} total):\n")
    
    # Print in columns
    for i, font in enumerate(sorted(fonts), 1):
        print(f"{font:20}", end="")
        if i % 4 == 0:
            print()
    print("\n")

def preview_fonts(text, limit=10):
    """Preview text in multiple fonts"""
    fonts = ['standard', 'slant', 'banner', 'big', 'block', 'bubble', 
             'digital', 'isometric1', 'letters', 'alligator'][:limit]
    
    for font in fonts:
        print(f"\n{'='*60}")
        print(f"Font: {font}")
        print('='*60)
        try:
            print(pyfiglet.figlet_format(text, font=font))
        except:
            print(f"Could not render with font: {font}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert text to ASCII art")
    parser.add_argument("text", nargs="?", help="Text to convert to ASCII art")
    parser.add_argument("-f", "--font", default="standard", help="Font to use (default: standard)")
    parser.add_argument("-l", "--list", action="store_true", help="List all available fonts")
    parser.add_argument("-p", "--preview", action="store_true", help="Preview text in multiple fonts")
    parser.add_argument("-o", "--output", help="Output file (optional)")
    
    args = parser.parse_args()
    
    if args.list:
        list_fonts()
    elif args.preview:
        if not args.text:
            print("Error: Please provide text to preview")
        else:
            preview_fonts(args.text)
    elif args.text:
        ascii_art = text_to_ascii_art(args.text, args.font)
        if ascii_art:
            if args.output:
                with open(args.output, "w") as f:
                    f.write(ascii_art)
                print(f"ASCII art saved to {args.output}")
            else:
                print(ascii_art)
    else:
        parser.print_help()
