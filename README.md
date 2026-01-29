game-utils
# Game Utilities
Useful classes, methods, and tools for building games in Pygame.

**Purpose:** Want to stash and build useful tools in a separate environment. 
**Goal:** Have a suite of tools available to integrate in future game builds.

## Outline
1. Game States (states/)
- MainMenu
- OptionsMenu 
- TitleState
>NOTE: Still trying to determine where scene_transitions would go, for now here.

2. Game Objects (objects/)
Player/Sprites 
- Basic methods
- Spritesheet processing
*Button*
*Tray*
- Holds Buttons, text, other elements in specific configuration
- Eventually, the tray itself could be moved or interacted with  
*Input*
- Centralize user input (How to keep custom responses by the Player, or Buttons on Menu?)
*DialogueBox*
*Camera*
*Timer* 
- Pill or scorebug, with font or sprite animation option
>NOTE: May move these into helpers/, had been referring colloquially to these as objects but technically they're all Classes, and Camera/Input/etc. are known helper classes.

3. Utilities (utils/)
Image
- Scale
- Warp
- Transform
- Recolor
- Sprite Animation (Frame-based, Rotation, Wiggle or Mirage, Squish, Bounce)
- Sprite xyz Motion (Walk, Jump)
>NOTE: Likely want to make helper Class ("Animation") for these Use methods for stateful behavior
Text
- Dialogue Resizing to Fit Container (Wrapping)
- Dialogue Scroll (Clip and Re-Blit Next Chunk)
- Return Key Name When Pressed
Glyphs
- Find Custom Font Glyph Dimensions and Store (for Cursor Mgmt.)
Files
- Various file utilities

4. Helpers (Helper Classses)
Animation
- Various repeatable animations for sprite objects.  
>NOTE: Still learning best practices for player methods vs. helper class vs. image manipulation utils.  
*Collisions*

5. Events (events/)
- Cursor Movement Tracking (e.g. Ninja)
- Video Input Tracking with OpenCV
- Bamboo Pen Pressure-based Game
- Joystick Input (get Gamecube adapter $20 and handle joystick events)
>NOTE: Not totally sure about this but may revisit

## Resources
Links to tutorials, articles, or documentation used to complete the project. 

## Lessons and Conclusions
Self-explanatory. 