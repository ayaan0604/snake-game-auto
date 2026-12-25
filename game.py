import pygame
from config import config
from ui import UI
from snake import Snake
from apple import Apple


RUNNING = True

class Game:
    def __init__(self):
        self.ui = UI()
        self.snake = Snake(0,0)
        self.apple = Apple(config.WINDOW_WIDTH//2, config.WINDOW_HEIGHT//2)
        self.RUNNING = True
        self.score = 0
        self.clock = pygame.time.Clock()
        self.frame_rate = 20
        self.frame_iteration = 0

        self.manual_control = True
    

    def handle_event(self, event):

        if not self.manual_control:
            return

        if event.type == pygame.QUIT:
            self.RUNNING = False
            return

        if event.type == pygame.KEYDOWN:

            keydown_event_actions = {
                pygame.K_UP : "up",
                pygame.K_DOWN : "down",
                pygame.K_LEFT : "left",
                pygame.K_RIGHT : "right",
            }
            if event.key in keydown_event_actions:
                self.snake.change_direction(keydown_event_actions[event.key])

            elif event.key == pygame.K_q:
                self.RUNNING = False

        
               
    def handle_action(self, action):

        clockwise = ['up', 'right', 'down', 'left']

        current_dir_idx = clockwise.index(self.snake.direction)

        new_direction = self.snake.direction

        if action == 'left':
            new_direction = clockwise[ (current_dir_idx-1) % 4 ]
        elif action == 'right':
            new_direction = clockwise[ (current_dir_idx+1) % 4 ]

        self.snake.change_direction(new_direction)

        
    
    def collision(self, block1, block2=None) ->bool:
        if block2 is None:
            block2 = self.snake.head

        x1, y1 = block1.center
        x2, y2 = block2.center


        offset = 3
        limit = config.BLOCK_SIZE//2 + offset

        return (abs(x1-x2) < limit) and (abs(y1-y2) < limit )

    def is_self_collision(self, head = None):
        if head is None:
            head = self.snake.head
        

        for block in self.snake.body:
            if block is head:
                continue

            if self.collision(head, block):
                return True

    def is_wall_collision(self, block = None):
        if block is not None:
            head = block
        else:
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

        self.apple.position_randomly()

        while(not valid()):
            self.apple.position_randomly()
            


    def restart(self):
        self.place_apple()
        self.snake.restart()
        self.score = 0
        self.RUNNING = True
        self.frame_iteration = 0

    def play_next(self, action = None):
        #action can be right, left, forward

        self.frame_iteration += 1

        reward = 0
        
        grow = False
        if self.apple_collision():
            reward = 10
            self.score += 1
            grow = True
            self.place_apple()

        
        

        if action:
            self.handle_action(action)

        for event in pygame.event.get():
            self.handle_event(event)

        self.snake.move_forward(grow = grow)
        
        if (self.is_self_collision() or 
            self.is_wall_collision() or 
            self.frame_iteration > 100 * len(self.snake.body)
        ):  
            self.RUNNING = False
            reward = -10

        self.ui.draw_game(self.snake.body, self.apple, self.score)

        #self.clock.tick(self.frame_rate)

        return reward, not self.RUNNING , self.score

    def run(self):
        
        while(self.RUNNING):
            
                    
            grow = False
            if self.apple_collision():
                self.score += 1
                grow = True
                self.place_apple()
    
            
            self.snake.move_forward(grow = grow)
    

            for event in pygame.event.get():
                self.handle_event(event)
            
            if self.is_self_collision() or self.is_wall_collision():
                self.restart()


            self.ui.draw_game(self.snake.body, self.apple, self.score)
            self.clock.tick(self.frame_rate)
    
            
    
        
    
        pygame.quit()



if __name__ == "__main__":

    game = Game()
    game.run()