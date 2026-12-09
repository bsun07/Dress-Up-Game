
import pygame
import os
import sys

# Find the correct folder for assets
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, "Assets")


# Load character base png
base = pygame.image.load(
    os.path.join(ASSETS_DIR, "base.png")
).convert_alpha()

# Resize character to fit in window
base = pygame.transform.scale(base, (655, 960))


# Load base clothes
bshirt = pygame.image.load(
    os.path.join(ASSETS_DIR, "bshirt.png")
).convert_alpha()

bpants = pygame.image.load(
    os.path.join(ASSETS_DIR, "bpants.png")
).convert_alpha()

bsocks = pygame.image.load(
    os.path.join(ASSETS_DIR, "bsocks.png")
).convert_alpha()


# Resize clothes to fit character
bsocks = pygame.transform.scale(bsocks, (655, 960))
bpants = pygame.transform.scale(bpants, (655, 960))
bshirt = pygame.transform.scale(bshirt, (655, 960))
