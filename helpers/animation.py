'''
Intent: Create an Animation helper class or similar to make animations reusable across projects.

Jump: Self-explanatory, allow single or double, allow power increase. Make compatible with Z-Scale?

Spin: Spin the sprite 360deg.

Blink: Easy? Or harder than it seems?

Walk: Simple walk animation cycle. Move in x or x,y directions. 

Wander: Random wandering away (can it return to the original position automatically? 
after X seconds automatically chart a path direct to origin.)

Warp: Pokemon "roar" animation style.
Stretch: Similar but without wiggle. Includes squish. Include "bounceback"/"boing"?
Waver: Shift pixels in a sine wave shimmery way.
Shuffle: Waggle back and forth, decaying back to stationary at zero.

Cut: Remove a stripe of pixels out. Input the direction. Do progressively or all at once. 

Z-Scale: Rescale image intelligently before blitting to give the impression of motion in- and out-of page.
(e.g. along the "z" axis). 

NOTE: Consider spritesheets.
NOTE: Should enforce simplified input, e.g. args are only the Surface and Rect (or the Class? or Sprite? TBD)
'''

def simple_scale_z(image,z_start,z_velo,z_accel):
    '''Function to rescale an image before blitting in a pattern that honors gravity, etc.
    (Makes it look like it's moving "into the page" or "out of the page.)
    Ideally works for both top-down and first person.'''
    pass
