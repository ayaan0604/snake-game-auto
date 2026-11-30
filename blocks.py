from pygame import Rect
from config import config

class Block(Rect):
    def __init__(self, color, x, y):
        self.color = color
        super().__init__(x,y, config.BLOCK_SIZE, config.BLOCK_SIZE)
