'''
Intent: Manipulate images in a standalone fashion. Careful of manipulating sprite images, consider 
if the function should be a method (if it requires use of any attrs) 
or part of helper class Animation (if... uh... it's complicated).
'''
import math, pygame

def cut_star(center_x, center_y, min_radius, max_radius, num_points, num_zigzags):
    '''Draw a sawtooth star pattern of n points. TODO: Add rotation options.'''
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
    new_rect = new_surf.get_rect() # Set the rect
    
    # Return image 
    return new_surf, new_rect


#%% Previously: warp.py, want to finish and integrate with image utils.
'''
Want to mimic the old-school animation that stretched pokemon slightly left-up and right-up to mimic "roaring."

Source: https://github.com/davidpendergast/pygame-utils/blob/main/warp.py
Never quite got it working, TBD.
'''
import typing
import pygame
import numpy
import cv2

def warp(surf: pygame.Surface,
         warp_pts,
         smooth=True,
         out: pygame.Surface = None) -> typing.Tuple[pygame.Surface, pygame.Rect]:
    """Stretches a pygame surface to fill a quad using cv2's perspective warp.

        Args:
            surf: The surface to transform.
            warp_pts: A list of four xy coordinates representing the polygon to fill.
                Points should be specified in clockwise order starting from the top left.
            smooth: Whether to use linear interpolation for the image transformation.
                If false, nearest neighbor will be used.
            out: An optional surface to use for the final output. If None or not
                the correct size, a new surface will be made instead.

        Returns:
            [0]: A Surface containing the warped image.
            [1]: A Rect describing where to blit the output surface to make its coordinates
                match the input coordinates.
    """
    if len(warp_pts) != 4:
        raise ValueError("warp_pts must contain four points")

    w, h = surf.get_size()
    is_alpha = surf.get_flags() & pygame.SRCALPHA

    # XXX throughout this method we need to swap x and y coordinates
    # when we pass stuff between pygame and cv2. I'm not sure why .-.
    src_corners = numpy.float32([(0, 0), (0, w), (h, w), (h, 0)])
    quad = [tuple(reversed(p)) for p in warp_pts]

    # find the bounding box of warp points
    # (this gives the size and position of the final output surface).
    min_x, max_x = float('inf'), -float('inf')
    min_y, max_y = float('inf'), -float('inf')
    for p in quad:
        min_x, max_x = min(min_x, p[0]), max(max_x, p[0])
        min_y, max_y = min(min_y, p[1]), max(max_y, p[1])
    warp_bounding_box = pygame.Rect(int(min_x), int(min_y),
                                    int(max_x - min_x),
                                    int(max_y - min_y))

    shifted_quad = [(p[0] - min_x, p[1] - min_y) for p in quad]
    dst_corners = numpy.float32(shifted_quad)

    mat = cv2.getPerspectiveTransform(src_corners, dst_corners)

    orig_rgb = pygame.surfarray.pixels3d(surf)

    flags = cv2.INTER_LINEAR if smooth else cv2.INTER_NEAREST
    out_rgb = cv2.warpPerspective(orig_rgb, mat, warp_bounding_box.size, flags=flags)

    if out is None or out.get_size() != out_rgb.shape[0:2]:
        out = pygame.Surface(out_rgb.shape[0:2], pygame.SRCALPHA if is_alpha else 0)

    pygame.surfarray.blit_array(out, out_rgb)

    if is_alpha:
        orig_alpha = pygame.surfarray.pixels_alpha(surf)
        out_alpha = cv2.warpPerspective(orig_alpha, mat, warp_bounding_box.size, flags=flags)
        alpha_px = pygame.surfarray.pixels_alpha(out)
        alpha_px[:] = out_alpha
    else:
        out.set_colorkey(surf.get_colorkey())

    # XXX swap x and y once again...
    return out, pygame.Rect(warp_bounding_box.y, warp_bounding_box.x,
                            warp_bounding_box.h, warp_bounding_box.w)