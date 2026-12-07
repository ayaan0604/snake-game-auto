import pygame
from config import config
from ui import UI
from snake import Snake
import time

RUNNING = True

class Game:
    def __init__(self):
        self.ui = UI()
        self.snake = Snake(0,0)
        self.RUNNING = True

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.RUNNING = False
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.snake.move_up()
                
            if event.key == pygame.K_DOWN:
                self.snake.move_down()

            if event.key == pygame.K_LEFT:
                self.snake.move_left()

            if event.key == pygame.K_RIGHT:
                self.snake.move_right()

    def run(self):
        
        while(self.RUNNING):
            self.ui.draw_game(self.snake.body)

            for event in pygame.event.get():
                self.handle_event(event)
            
            self.snake.move_forward(grow=False)
            
            time.sleep(0.5)
           
            
        pygame.quit()



if __name__ == "__main__":
    # pygame.init()

    # surface = pygame.display.set_mode((config.WINDOW_WIDTH,config.WINDOW_HEIGHT))
    
    # block = pygame.Rect(10,10, 10,10)

    
    while(False):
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

    # pygame.quit()        

    game = Game()
    game.run()