# Cutout certain parts of an image OR a default rect
import math, pygame

def cut_star(center_x, center_y, min_radius, max_radius, num_points, num_zigzags):
    '''Draw a sawtooth star pattern. TODO: Add rotation options.'''
    points = []
    # Calculate the amplitude of the zigzag
    amplitude = (max_radius - min_radius) / 2
    # Calculate the average radius
    avg_radius = (max_radius + min_radius) / 2
    # Loop
    for i in range(num_points + 1):
        # Calculate the angle, spanning a full circle
        angle = (i / num_points) * 2 * math.pi

        # Calculate the radius using a sine wave for oscillation
        # num_zigzags determines how many "spikes" are in the circle
        radius_offset = amplitude * math.sin(angle * num_points) # NOTE: Replaced num_zigzags with num_points, not sure what the intent there was?
        current_radius = avg_radius + radius_offset

        # Convert polar coordinates to Cartesian coordinates
        x = center_x + current_radius * math.cos(angle)
        y = center_y + current_radius * math.sin(angle)

        points.append((x, y))

    # Return
    return points

def cut_corners(surf, rect):
    '''For trimming the corners of an image.'''
    # Ingest the image surf and rect 
    img_width, img_height = rect.get_width(), rect.get_height()
    
    # Make a pixel at 5x5 corners on the image_surface transparent
    topleft = [(x, y) for y in range(5) for x in range(5)]
    topright = [(x,y) for x in range(img_width - 5, img_width) for y in range(5)] # topright
    bottomright = [(x,y) for x in range(img_width - 5, img_width) for y in range(img_height - 5, img_height)] # bottomright
    bottomleft = [(x,y) for x in range(5) for y in range(img_height - 5, img_height)] # bottom left
    
    for pixel in topleft + topright + bottomright + bottomleft:
        new_surf = surf.set_at(pixel,  (0,0,0) + (0,)) # R, G, B, Alpha (0 for transparent)
    new_rect = new_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)) # Set the rect
    
    # Return image 
    return new_surf, new_rect
    
if __name__ == "__main__":
    # Set screen dimensions 
    SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500
    # Import test image: 8grid 
    
    # Create custom, simple white square
    
    # Set solid background
    
    # Test: cut_star
    
    # Test: cut_corners 
    
    pass
    