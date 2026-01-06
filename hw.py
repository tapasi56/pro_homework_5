import pygame

pygame.init()
screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Light Bulb Game")

bulb_on = pygame.image.load("bulb_on.png")
bulb_off =pygame.image.load("bulb_off.png")
bulb_rect = bulb_off.get_rect(center=(200, 200))

is_on = True

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if bulb_rect.collidepoint(event.pos):
                    is_on = not is_on

