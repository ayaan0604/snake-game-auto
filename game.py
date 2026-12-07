import pygame
from config import config


RUNNING = True



if __name__ == "__main__":
    pygame.init()

    surface = pygame.display.set_mode((config.WINDOW_WIDTH,config.WINDOW_HEIGHT))
    
    block = pygame.Rect(10,10, 10,10)

    
    while(RUNNING):
        surface.fill(config.colors.BACKGROUND)
        pygame.draw.rect(surface, config.colors.GREEN, block)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                RUNNING = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    print("Spacebar")
                elif event.key == pygame.K_q:
                    RUNNING = False

                elif event.key == pygame.K_DOWN:
                    block.y += 10
                elif event.key == pygame.K_UP:
                    block.y -= 10
                elif event.key == pygame.K_LEFT:
                    block.x -= 10
                elif event.key == pygame.K_RIGHT:
                    block.x += 10
                

            elif event.type == pygame.MOUSEBUTTONDOWN:
                print(f"Mouse button {event.button} clicked at {event.pos}")

    pygame.quit()        