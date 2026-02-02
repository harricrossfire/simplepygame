import pygame, sys

pygame.init()
window_size = (400, 400)
screen = pygame.display.set_mode(window_size,0,32)
clock = pygame.time.Clock()
player_image = pygame.image.load('Knight_Normal.png').convert_alpha()
while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
    screen.fill((0,0,0))
    screen.blit(player_image, (100, 100))
    pygame.display.update()
    clock.tick(60)