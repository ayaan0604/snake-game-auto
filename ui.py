import pygame
from config import config

class UI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH,config.WINDOW_HEIGHT))
        self.font = pygame.font.Font(None, 25)


    def draw_screen(self):
        self.screen.fill(config.colors.BACKGROUND)
    

    def draw_snake(self, snake):
        for block in snake:
            pygame.draw.rect(self.screen, block.color, block)

    def draw_apple(self, apple):
        pygame.draw.rect(self.screen, apple.color, apple)

    def draw_score(self, score:int = 0):
        score_surface = self.font.render(f"Score: {score}", antialias=True, color=config.colors.WHITE)
        score_rect = score_surface.get_rect(topleft = (0,0))
        self.screen.blit(score_surface, score_rect)


    def draw_game(self, snake, apple, score):
        self.draw_screen()
        self.draw_snake(snake)
        self.draw_apple(apple)
        self.draw_score(score)
        pygame.display.flip()