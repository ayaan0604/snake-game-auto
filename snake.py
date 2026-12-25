from blocks import Block
from config import config
import time
import random

class Snake:
    def __init__(self, head_x, head_y):
        self.head = Block(color= config.colors.BLUE,x = head_x, y = head_y)
        self.body = [self.head]
        self.direction = 'right'
        

    def _get_new_block(self, x, y):
        return Block(color = config.colors.GREEN, x = x, y = y)

    
    def move_forward(self, grow = False):

        
        x_old = self.head.x
        y_old = self.head.y

        x_new, y_new = x_old, y_old

        if self.direction == 'up':
            y_new -= config.BLOCK_SIZE
        if self.direction == 'down':
            y_new += config.BLOCK_SIZE
        if self.direction == 'left':
            x_new -= config.BLOCK_SIZE
        if self.direction == 'right':
            x_new += config.BLOCK_SIZE

        self.head.x = x_new
        self.head.y = y_new
            
        new_block = self._get_new_block(x = x_old, y = y_old)
        self.body.insert(1, new_block)

        if not grow:
            self.body.pop()

        self.last_moved = time.time()

    def _get_random_block(self):
        widht_blocks = config.WINDOW_WIDTH//config.BLOCK_SIZE
        height_blocks = config.WINDOW_HEIGHT//config.BLOCK_SIZE

        spawn_boundry = 4

        block_x = random.randint(spawn_boundry, widht_blocks-spawn_boundry)
        block_y = random.randint(spawn_boundry, height_blocks-spawn_boundry)

        x,y = block_x * config.BLOCK_SIZE, block_y * config.BLOCK_SIZE

        return x,y
            
    def restart(self):
        self.head.x, self.head.y = self._get_random_block()
        self.body = [self.head]
        self.direction = random.choice(['up','down', 'left', 'right'])
    
    def move_up(self):
        if self.direction != "down":
            self.direction = 'up'

    def move_down(self):
        if self.direction != "up":
            self.direction = 'down'

    def move_right(self):
        if self.direction != "left":
            self.direction = 'right'

    def move_left(self):
        if self.direction != "right":
            self.direction = 'left'

    def change_direction(self, direction):
        action_map = {
            'up' : self.move_up,
            'down' : self.move_down,
            'right' : self.move_right,
            'left' : self.move_left
        }

        if direction in action_map:
            action_map[direction]()