import pygame
from world import World

#CONFIG BLOCK

CELL = 20


def pgtest():

    pygame.init()

    screen = pygame.display.set_mode((300,200))

    screen.fill((135,206,235))

    pygame.draw.rect(screen , (255,255,0), (100,80,100,100))

    pygame.draw.rect(screen, (255,0,0),(140,130,20,50))

    pygame.display.flip()

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

    pygame.quit()

    return


def render(screen,world):

    screen.fill((0,0,0))

    # snake rendering

    for node in world.snake.body:

        node_x,node_y = node

        pygame.draw.rect(screen , (0,255,0), (node_x*CELL, node_y*CELL, CELL, CELL))

    # food rendering


    fx,fy = world.food.pos

    pygame.draw.rect(screen, (255,0,0), (fx*CELL, fy*CELL, CELL, CELL))

    #score display

    font = pygame.font.SysFont(None,36)

    label = font.render(f"Score : {world.score}", True, (255,255,255))

    screen.blit(label, (10,10))


    # game-restart

    if world.status == "dead":

        font = pygame.font.SysFont("arialunicode",36)
        
        label = font.render("お前はもう死んでいる!!", True, (255,255,255))

        rect = label.get_rect(center = (world.width*CELL//2, world.height*CELL//2))

        screen.blit(label,rect)

        label2 = font.render("Press R to Restart", True, (255,255,255))
        
        rect = label2.get_rect(center = (world.width*CELL//2, world.height*CELL//2+40))

        screen.blit(label2,rect)


    pygame.display.flip()

    

    return




if __name__ == "__main__":

    pygame.init()

    #pgtest()

    world = World(10,10)

    screen = pygame.display.set_mode((world.width*CELL, world.height*CELL))
        
    render(screen,world)

    running = True
        
    while running:
                
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                
                running = False
            
    pygame.quit()