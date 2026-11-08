import pygame
from world import World
from renderer import render, CELL


#config-block

WIDTH = 40
HEIGHT = 40
KEYDICT = {pygame.K_UP : (0,-1),
        pygame.K_DOWN : (0,1),
        pygame.K_LEFT : (-1,0),
        pygame.K_RIGHT : (1,0)}

pygame.init()

world = World(WIDTH, HEIGHT)

screen = pygame.display.set_mode((world.width*CELL, world.height*CELL))
        
render(screen,world)

running = True

clock = pygame.time.Clock()
        
while running:


    direction = None
                
    for event in pygame.event.get():
            
        if event.type == pygame.QUIT:
                
            running = False

        if event.type == pygame.KEYDOWN and event.key in KEYDICT:

            direction = KEYDICT[event.key]

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and world.status == "dead":

            world = World(WIDTH,HEIGHT)

    #temporal-block

    if world.status == "alive":

        world.step(direction)

    # if world.status == "dead":

    #     print("お前はもう死んでいる!!")

    #     running = False

    render(screen,world)

    clock.tick(10)
            
pygame.quit()

