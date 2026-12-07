from pygame import Rect
from config import config

class Block(Rect):
    def __init__(self, color, x, y):
        self.color = color
        super().__init__(x,y, config.BLOCK_SIZE, config.BLOCK_SIZE)

    @property
    def bounding_box(self):
        return (self.topleft, self.topright, self.bottomleft, self.bottomright)

    @property
    def center(self):
        return (self.centerx, self.centery)