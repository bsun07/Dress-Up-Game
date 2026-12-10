# Dress-Up-Game
![Poster](EX.png)

FINAL PROJECT - A character dress-up game featuring six asset categories.

**BY:** Melody Sun

**COURSE:** Creative Coding 26/FA-MSCI-306-03 

**SEMESTER:** Fall 2026

## About the Project
This project is a dress up game featuring a male character. In this game, you can click through six different asset categories (front hair, back hair, shirt, pants, jacket. and shoes) with each category containing around two to three different options. This game is a call back to games I used to play growing up which, obviously, were dress up games. I enjoy dress up games even now so I felt that this would be a fitting topic for my final project. Furthermore, I have a lot of love for character design which made this project more fun as I got to see a character I created come alive in many different forms.

## How This Code Works
- **Language:** Python
- **Library:** Pygame, a free, open-source Python library that is widely used to create 2D interactive games.

The program loads all the character and clothing images from the Assets folder and organizes them into dictionaries based on their categories. Then, it creates the game window, category buttons, and clothing display slots. When the player clicks a category button, the game displays the available clothing options for that category, and when they click a clothing thumbnail, the selected item is added to the character. The character is drawn in layers, with the back hair appearing behind the base character and the clothing and front hair appearing on top. The game continuously checks for mouse clicks and other events, updates the screen to reflect the player's selections, and repeats until the player closes the window.

## Features
- Customizable male character
- Six asset categories:
  - Front hair
  - Back hair
  - Shirts
  - Pants
  - Jackets
  - Shoes
- 2–3 options per category
- Mix-and-match customization

## To Play

### Via Download
[Download Dress Up Game](./DressUpGame.zip)

1. Download game exe above
2. Double click or extract downloaded file
3. **WINDOWS ONLY // YOU MAY HAVE TO GIVE PERMISSION TO OPEN EXE FILES VIA SETTINGS**

### Via Building
1. [Install Python (3.12.0)](https://www.python.org/downloads/release/python-3120/)
2. Open Terminal // Cmd + Space (Mac only)
3. ```python3.12 -m pip install pygame```
4. Make sure main.py, basecharacter.py, and Assets folder is in one folder
5. Open main.py file and press run > run module

## Files
- `DressUpGame.zip` - A downloadable file with all the code and assets complied together.
- `main.py` - This py file contains all the code for drawing assets, checking for events, etc. essentially runs the game.
- `basecharacter.py` - This py file contains assets for the base character sprite (the starting look).
- `Assets` - This folder contains the assets used in the game
- `requirement.txt` - Required libraries to build the game.
- `pyinstaller` - Updated code made specifically to make game downloadable (bundles python files into a standalone executable, makes game runnable without python). Ignore this unless you want to upload to web (windows only).
- `DEMO.mov` - Video demonstrating how the dress up game works. 
