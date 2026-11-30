from dataclasses import dataclass

@dataclass(frozen=True)
class Colors:
    WHITE = (255,255,255)
    BLACK = (0,0,0)
    GREEN = (3,166,28)
    BACKGROUND = (9,5,10)
    RED = (209,30,6)
    BLUE = (52, 76,235)



@dataclass(frozen=True)
class Config:
    WINDOW_WIDTH = 1000
    WINDOW_HEIGHT = 500
    BLOCK_SIZE = 20

    colors = Colors()

config = Config()