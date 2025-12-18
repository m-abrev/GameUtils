# Cutout certain parts of an image
import math, pygame

def draw_concentric_zigzag(center_x, center_y, min_radius, max_radius, num_points, num_zigzags):
    '''Draw a sawtooth star pattern.'''
    points = []
    # Calculate the amplitude of the zigzag
    amplitude = (max_radius - min_radius) / 2
    # Calculate the average radius
    avg_radius = (max_radius + min_radius) / 2

    for i in range(num_points + 1):
        # Calculate the angle, spanning a full circle
        angle = (i / num_points) * 2 * math.pi

        # Calculate the radius using a sine wave for oscillation
        # num_zigzags determines how many "spikes" are in the circle
        radius_offset = amplitude * math.sin(angle * num_zigzags)
        current_radius = avg_radius + radius_offset

        # Convert polar coordinates to Cartesian coordinates
        x = center_x + current_radius * math.cos(angle)
        y = center_y + current_radius * math.sin(angle)

        points.append((x, y))

    # The drawing logic would go here, connecting the points
    # For example, using a drawing library's line function:
    # for j in range(len(points) - 1):
    #     draw_line(points[j], points[j+1])
    return points



def cut_corners(self):
    '''
    For use in blitting a surface (rectangle) and trimming its corners to give a softened (pixelated) "button" look. 
        
    :self: Class object
    '''
    # Create the Pause Menu surface (image)
    self.menu_width, self.menu_height = int(round(self.game.SCREEN_WIDTH * 0.25)), int(round(self.game.SCREEN_HEIGHT * 0.75))
    self.menu_surface = pygame.Surface((self.menu_width, self.menu_height), pygame.SRCALPHA) # SRCALPHA for per-pixel alpha
    self.menu_surface.fill((0,0,0) + (200,)) # WHITE semi-transparent
    
    # Make a pixel at 5x5 corners on the image_surface transparent
    topleft = [(x, y) for y in range(5) for x in range(5)]
    topright = [(x,y) for x in range(self.menu_width - 5, self.menu_width) for y in range(5)] # topright
    bottomright = [(x,y) for x in range(self.menu_width - 5, self.menu_width) for y in range(self.menu_height - 5, self.menu_height)] # bottomright
    bottomleft = [(x,y) for x in range(5) for y in range(self.menu_height - 5, self.menu_height)] # bottom left
    
    for pixel in topleft + topright + bottomright + bottomleft:
        self.menu_surface.set_at(pixel,  (0,0,0) + (0,)) # R, G, B, Alpha (0 for transparent)
    self.menu_rect = self.menu_surface.get_rect(center=(self.game.SCREEN_WIDTH//2,self.game.SCREEN_HEIGHT//2)) # Set the rect