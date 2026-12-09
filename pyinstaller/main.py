# for pyinstaller (so others can download and play game without building)
import os
import sys

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, "Assets")
# imports pygame libarary into program
import pygame

# initialize game / prepares pygane to run my game
pygame.init()
# creates fonts object with font family source sans 3 and font size 22
font = pygame.font.SysFont("Source_Sans_3", 22)

# creates game window
screen = pygame.display.set_mode((655,960))

# defines the colors that will be used in the game using RGB values
WHITE = (210, 219, 235)
DARKBLUE = (106, 121, 255)
BLUE = (106, 133, 180)
BLUEBLACK = (9, 24, 71)
LIGHTBLUE = (220, 226, 247)

# cretes dictionary called buttons that stores the position and sizes of each asset category button
buttons = {
    "Front Hair": pygame.Rect(285, 110, 85, 45),
    "Back Hair": pygame.Rect(375, 110, 85, 45),
    "Shirt": pygame.Rect(465, 110, 85, 45),
    "Pants": pygame.Rect(555, 110, 85, 45),
    "Jacket": pygame.Rect(375, 165, 85, 45),
    "Shoes": pygame.Rect(465, 165, 85, 45)
    }

# creates dictionary called clothesdisplay to store the thumbnails for each asset
clothesdisplay = {
    1: pygame.Rect(382.5, 220, 160, 160),
    2: pygame.Rect(382.5, 395, 160, 160),
    3: pygame.Rect(382.5, 570, 160, 160),
    }
# creates a dictionary called clothes that stores all asset images separated into their categories
clothes = {
    category: [
        pygame.transform.scale( #loads image from assets folder
            pygame.image.load(
                os.path.join(ASSETS_DIR, f"{prefix}{i}.png")
        ).convert_alpha(), # opens images and converts it to support transparency
            (655, 960) # resizes clothing image to match game window dimensions
        )
        for i in range(1, count + 1) # repeats process for all images
    ]
    # code from forum post on stack overflow // loops through each clothing category, its file name prefix, and number of images it has
    for category, prefix, count in [
        ("Front Hair", "fhair", 3),
        ("Back Hair", "hair", 3),
        ("Shirt", "shirt", 3),
        ("Pants", "pants", 3),
        ("Jacket", "jacket", 2),
        ("Shoes", "shoes", 3),
    ]
}
# sets front hair as the selected category when the game loads
selected = "Front Hair"
# creates a dictionary called wearing that stores currently selected items in each category, all set to none (nothing selected) at the start
wearing = {
    "Front Hair": None,
    "Back Hair": None,
    "Shirt": None,
    "Pants": None,
    "Jacket": None,
    "Shoes": None,
}

#stored character's base assets on a different py file and this code imports it into the main py file
import basecharacter

# variable that controls whether game continues running
gamerun = True

while gamerun:
    # events are mostly gathered and frankensteined from official pygame page // gathers any events that may happen in game (e.g. mouse clicks and closing the window)
    for event in pygame.event.get():
        
        # checks if player clicked close button on the game
        if event.type == pygame.QUIT:
            gamerun = False #stops loop
            
        # checks whether player pressed the mouse button
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # check if left button was clicked

                # creates a variable to check if category button was clicked
                button_clicked = False
                # loops through every clothing category and its corresponding button
                for category, button in buttons.items():
                    if button.collidepoint(event.pos): # checks if mouse is in hit box
                        selected = category # changes selected category to the button that was clicked
                        button_clicked = True # indicates category button was clicked
                        break # stops checking wehn match is found
 
                # check if clothing box was not clicked
                if not button_clicked:
                    for i, slot in clothesdisplay.items(): # loops through display slot and number
                        if slot.collidepoint(event.pos): # checks if mouse is in hit box 
                            if i <= len(clothes[selected]): # check if selected clothing category has image
                                wearing[selected] = clothes[selected][i - 1] # stores chosen clothing image in wearing dictionary under selected category
                    
    # fill background
    screen.fill(WHITE)

     # display selected back hair
    if wearing["Back Hair"] is not None:
        # draws selected back hair image on screen at the specified location
        screen.blit(wearing["Back Hair"], (-70, 0))

    # display character assets from basecharacter file
    screen.blit(basecharacter.base, (-70, 0))
    if wearing ["Shirt"] is None: # checks if player has selected a shirt or not
        screen.blit(basecharacter.bshirt, (-70, 0)) # if they haven't, display shirt
        # same thing as above for base pants and shoes
    if wearing ["Pants"] is None:
        screen.blit(basecharacter.bpants, (-70, 0))
    if wearing ["Shoes"] is None:
        screen.blit(basecharacter.bsocks, (-70, 0))

    # display selected shoes
    if wearing["Shoes"] is not None: # draw selected shoes at specified location, repeats for pants, shirt, jacket, and front hair
        screen.blit(wearing["Shoes"], (-70, 0))

    # display selected pants
    if wearing["Pants"] is not None:
        screen.blit(wearing["Pants"], (-70, 0))

    # display selected shirt
    if wearing["Shirt"] is not None:
        screen.blit(wearing["Shirt"], (-70, 0))
        
    # display selected jacket
    if wearing["Jacket"] is not None:
        screen.blit(wearing["Jacket"], (-70, 0))

    # display selected front hair
    if wearing["Front Hair"] is not None:
        screen.blit(wearing["Front Hair"], (-70, 0))


    # draw category buttons
    for category, button in buttons.items():
        # chercks if current category is the one selected by the player
        if selected == category: # sets color to DARKBLUE if selected
            color = DARKBLUE
        else:
            color = BLUE # set color to BLUE if not selected

        pygame.draw.rect(screen, color, button) # draw category button
        pygame.draw.rect(screen, BLUEBLACK, button, 2) # draw border for button

        text = font.render(category, True, BLUEBLACK) # add text into button
        screen.blit(text, text.get_rect(center=button.center)) # centers the text

   # draw clothing slots
    for i, slot in clothesdisplay.items():

        if i <= len(clothes[selected]): # checks if selected clothing category has image for the current slot
            pygame.draw.rect(screen, LIGHTBLUE, slot) # draw rectangle for clothing slot
            pygame.draw.rect(screen, DARKBLUE, slot, 3) # draw border for clothing slot

    # code from forum post on stack flow, frankensteined with my knowledge with what we learned in class // display clothing thumbnails
    for i, slot in clothesdisplay.items():
        if i <= len(clothes[selected]): # checks if selected category has images
            clothing = clothes[selected][i - 1] # gets clothing image from selected category using its index
            crop = clothing.get_bounding_rect() # finds smallest rectangle that contains all the non-transparent parts of the image

            if crop.width > 0 and crop.height > 0: # checks if cropped image has a width and height more than zero
                thumbnail = clothing.subsurface(crop) # extracts visible image in the bounding box

                # calculate scale while preserving aspect ratio
                scale = min(98 / crop.width, 144 / crop.height)

                new_width = int(crop.width * scale) # calculates new width and converts it to an integer
                new_height = int(crop.height * scale)  # calculates new heigh and converts it to an integer

                # resizes thumbnail to its new width and height
                thumbnail = pygame.transform.smoothscale(
                    thumbnail, (new_width, new_height)
                )
                # positions thumbnail at specified position and draws it
                position = thumbnail.get_rect(center=slot.center)
                screen.blit(thumbnail, position)

        #makes sure all assets are updated / viewable on screen
    pygame.display.flip()

# closes pygame and resets everything when game loops ends
pygame.quit()
