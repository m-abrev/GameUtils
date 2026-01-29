'''
Examine or manipulate font glyphs. 
Use Cases:
- Create a dict of font glyph "metrics" (w,h for each glyph) in order to calculate length and properly place objects 
in relation.
- Create a font from a dir of glyphs.
- 
'''
import pygame

CHARACTERS_LIST = [
    # Lowercase letters
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    # Uppercase letters
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
    # Digits
    '0','1','2','3','4','5','6','7','8','9',
    # Basic special characters (US keyboard)
    ' ', '!', '"', '#', '$', '%', '&', "'", '(', ')',
    '*', '+', ',', '-', '.', '/', ':', ';', '<', '=',
    '>', '?', '@', '[', '\\', ']', '^', '_', '`',
    '{', '|', '}', '~'
]

def produce_glyph_dict(pgfont):
    ''''''
    ## Set pgfont
    # font = pygame.font.SysFont('Arial', 50) # Use a system font (adjust 'Arial' as needed)
    # Iterate through the character list
    char_dict = {}
    for char in CHARACTERS_LIST:
        # Determine the width and height of the individual character
        width, height = pgfont.size(char)
        char_dict[char] = (width, height) # Set key = tuple with (w, h)

        # Render the text into a Surface (this doesn't blit it to the screen yet)
        # Arguments: text, anti-alias (True/False), color
        text_surface = pgfont.render(char, True, (255, 255, 255))

        # Get the dimensions from the surface's rectangle
        text_width = text_surface.get_width()
        text_height = text_surface.get_height()

    print(f"Rendered surface width: {text_width} pixels")
    print(f"Rendered surface height: {text_height} pixels")

def font_metrics(pgfont, text):    
    metrics = pgfont.metrics(text)
    for i, char in enumerate(text):
        # metrics returns a tuple of (min_x, max_x, min_y, max_y, advance_x)
        min_x, max_x, min_y, max_y, advance_x = metrics[i]
        glyph_width = max_x - min_x
        glyph_height = max_y - min_y
        print(f"Character: '{char}', Width: {glyph_width}, Height: {glyph_height}, Advance: {advance_x}")

    # NOTE: This is probably better... should compare the two and learn about the methods. Why am I only now hearing about metrics?