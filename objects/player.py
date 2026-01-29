'''
Intent: I'm not 100% but would like to use this as a reference for now. 
Want to build a (boilerplate) Player or Character class and test it with image-utils and Animation class. 
'''
# Imports
import pygame, sys, random, numpy, cv2, typing, math, pickle, pandas as pd # NOTE: Want to not use pandas to store the pokedex...

# Classes
class Pokemon(pygame.sprite.Sprite): # Inherit Sprite class functionality from pygame
    def __init__(self, poke_list, x_pos, y_pos):
        super().__init__() # Initialize parent class (Sprite)
        # Establish attrs
        self.scale = 2 # Want (120, 112) to scale up # TODO: Rebuild in option to scale up size of sprite imgs
        
        self.solution = poke_list # List of pokemon names (must match )
        self.reveal = False # Flips to "1" when an entry (correct or incorrect) is submit
        self.flip = False # Flips to "True" when changing targets 
        self.sprite_solution = [] # Solution sprites
        self.sprite_test = [] # Silhouette sprites
        for s in self.solution: # Load all solutions
            self.sprite_solution.append(pygame.image.load("assets/solution/"+str(s).lower()+".png")) 
            self.sprite_test.append(pygame.image.load("assets/silhouette/"+str(s).lower()+".png"))
    
        # Placement
        self.x = x_pos # Initial position, to be iterated in movement
        self.y = y_pos # Initial position, to be iterated in movement
        # Animation
        self.current = 0 # Initial image index, used for running through a list of Pokemon
        self.image = self.sprite_test[self.current] # Base sprite is the hidden test sprite (silhouette)
        # Sprite bounds
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.default_corners = [self.rect.topleft, self.rect.topright, self.rect.bottomright, self.rect.bottomleft]
        
        # Jumping
        self.y_speed, self.y_gravity, self.jump_h = 20, 10, 20 # Jump height and logic, think speed and height must match?  
        self.jumping = False
        # Shaking
        self.shake_size, self.shake_timer = 5, 10 # Magnitude, duration, decaying time remaining
        self.shake_t = 0
        self.shake_pos = self.rect.topleft
        self.shaking = False
        # Walking
        self.walk_size, self.walk_timer = 5, 10 # Magnitude, duration, decaying time remaining
        self.walk_pos = self.rect.topleft
        self.walking = False

    def jump(self):
        if self.jumping:
            self.rect.y -= self.y_speed 
            self.y_speed -= self.y_gravity 
            if self.y_speed < -self.jump_h: 
                self.y_speed = self.jump_h
                self.jumping = False    
    
    def walk(self):
        if self.walking:
            if self.walk_timer > 0:
                offset_x = random.randint(-self.walk_size, self.walk_size)
                offset_y = random.randint(-self.walk_size, self.walk_size)
                self.rect.topleft = (self.walk_pos[0] + offset_x, self.walk_pos[1] + offset_y)
                self.walk_timer -= 1
            else:
                self.walking = False
                self.rect.topleft = self.walk_pos # Reset to original position