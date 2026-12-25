from game import Game
from agent import Agent
import pygame
import os


def play(agent, game):

    current_state = agent.get_state(game)

    action = agent.get_action(current_state)
    move = agent.translate_action(action)

    reward, done, score = game.play_next(action=move)
    
    
    if done:
        game.restart()

if __name__ == "__main__":
    game = Game()
    agent = Agent()

    if not os.path.exists("saved_model.pkl"):
        print("Error: Model doesn't exist!")
        exit()
    
    agent.model.load()
    print("Model loaded successfully")

    agent.n_games = 500. #to control the age experience and randomness

    game.frame_iteration = 1000 #to prevent dying early
    game.manual_control = False #to prevent keyboard actions

    clock = pygame.time.Clock()
    
    playing = True
    
    while playing:
        play(agent, game)
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    playing = False

            if event.type == pygame.QUIT:
                playing = False

        clock.tick(30)

    pygame.quit()
        
        
        

    