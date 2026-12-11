import pygame
from config import config

class UI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH,config.WINDOW_HEIGHT))


    def draw_screen(self):
        self.screen.fill(config.colors.BACKGROUND)
    

    def draw_snake(self, snake):
        for block in snake:
            pygame.draw.rect(self.screen, block.color, block)

    def draw_apple(self, apple):
        pygame.draw.rect(self.screen, apple.color, apple)

    def draw_game(self, snake, apple):
        self.draw_screen()
        self.draw_snake(snake)
        self.draw_apple(apple)
        pygame.display.flip()