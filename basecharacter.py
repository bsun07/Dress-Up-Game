import pygame

#load character base png
base = pygame.image.load("Assets/base.png").convert_alpha()
#resize character to fit in window
base = pygame.transform.scale(base, (655, 960))
#load base clothes
bshirt = pygame.image.load("Assets/bshirt.png").convert_alpha()
bpants = pygame.image.load("Assets/bpants.png").convert_alpha()
bsocks = pygame.image.load("Assets/bsocks.png").convert_alpha()

#resize clothes to fit character
bsocks = pygame.transform.scale(bsocks, (655, 960))
bpants = pygame.transform.scale(bpants, (655, 960))
bshirt = pygame.transform.scale(bshirt, (655, 960))
