from config import config
from blocks import Block
import random


class Apple(Block):
    def __init__(self, x, y):
        self.color = config.colors.RED
        super().__init__(self.color, x, y)

    def position_randomly(self):
        widht_blocks = config.WINDOW_WIDTH//config.BLOCK_SIZE
        height_blocks = config.WINDOW_HEIGHT//config.BLOCK_SIZE

        border = 4
        
        block_x = random.randint(border, widht_blocks-border)
        block_y = random.randint(border, height_blocks-border)

        x,y = block_x * config.BLOCK_SIZE, block_y * config.BLOCK_SIZE

        self.x = x
        self.y = y 

        return x,y

    def position_center(self):
        self.x = config.WINDOW_WIDTH//2
        self.y = config.WINDOW_HEIGHT//2

    