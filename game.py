import pygame
from config import config
from ui import UI
from snake import Snake
from apple import Apple
import time

RUNNING = True

class Game:
    def __init__(self):
        self.ui = UI()
        self.snake = Snake(0,0)
        self.apple = Apple(config.WINDOW_WIDTH//2, config.WINDOW_HEIGHT//2)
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

    def collision(self, block1, block2) ->bool:
        x1, y1 = block1.center
        x2, y2 = block2.center


        offset = 3
        limit = config.BLOCK_SIZE//2 + offset

        return (abs(x1-x2) < limit) and (abs(y1-y2) < limit )

    def is_self_collision(self):
        for block in self.snake.body:
            if block is self.snake.head:
                continue

            if self.collision(self.snake.head, block):
                return True

    def is_wall_collision(self):
        head = self.snake.head

        if head.left < -1 or head.top< -1:
            return True

        if head.right> config.WINDOW_WIDTH or head.bottom > config.WINDOW_HEIGHT:
            return True

        return False

    def apple_collision(self):
        return self.collision(block1=self.snake.head, block2= self.apple)
        

    def place_apple(self):
        def valid():
            for block in self.snake.body:
                if self.collision(block1=self.apple, block2= block):
                    return False
            return True

        while(not valid()):
            self.apple.position_randomly()


    def restart(self):
        self.snake.restart()
        self.apple.position_center()

    def run(self):
        
        while(self.RUNNING):
            self.ui.draw_game(self.snake.body, self.apple)

           
            grow = False
            if self.apple_collision():
                grow = True
                self.place_apple()

            
            self.snake.move_forward(grow = grow)
            

            if self.is_self_collision() or self.is_wall_collision():
                self.restart()

            for event in pygame.event.get():
                self.handle_event(event)
            

            time.sleep(0.1)
           
                
            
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