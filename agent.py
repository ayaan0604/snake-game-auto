from collections import deque
from game import Game
from model import NNModel, QTrainer
from config import config
import numpy as np
import random
from helper import plot
from blocks import Block
import os

class Agent:
    def __init__(self):
        self.learning_rate = 0.001
        self.batch_size = 1000
        self.memory_size = 100000

        self.n_games = 0
        self.epsilon = 0 #randomness
        self.max_epsilon = 200
        self.gamma = 0.9 #discount rate
        self.memory = deque(maxlen= self.memory_size)

        self.model = NNModel(lr=self.learning_rate, hidden_layers=[256, 128])
        self.trainer =  QTrainer(model= self.model, lr = self.learning_rate, gamma= self.gamma)

    def dangerous_collision(self, block, game:Game):
        return bool(game.is_wall_collision(block) or game.is_self_collision(block))

    def get_state(self, game:Game):

        # [danger front, danger right, danger left,
        #  direction left, dright, dup, ddown,
        #  food left, fright, fup, fdown ]

        head = game.snake.head
        apple = game.apple
        bs = config.BLOCK_SIZE

        left_block = Block(color= None, x = head.x - bs, y = head.y)
        right_block = Block(color= None, x =head.x + bs, y = head.y)
        down_block = Block(color= None, x =head.x , y = head.y + bs)
        up_block = Block(color= None, x =head.x , y = head.y - bs)

        dir_left = game.snake.direction == 'left'
        dir_right = game.snake.direction == 'right'
        dir_up = game.snake.direction == 'up'
        dir_down = game.snake.direction == 'down'

        state = [
            #danger forward
            (dir_left and self.dangerous_collision(left_block, game)) or
            (dir_right and self.dangerous_collision(right_block, game)) or
            (dir_up and self.dangerous_collision(up_block, game)) or
            (dir_down and self.dangerous_collision(down_block, game)),

            #danger right
            (dir_left and self.dangerous_collision(up_block, game)) or
            (dir_right and self.dangerous_collision(down_block, game)) or
            (dir_up and self.dangerous_collision(right_block, game)) or
            (dir_down and self.dangerous_collision(left_block, game)),

            #danger left
            (dir_left and self.dangerous_collision(down_block, game)) or
            (dir_right and self.dangerous_collision(up_block, game)) or
            (dir_up and self.dangerous_collision(left_block, game)) or
            (dir_down and self.dangerous_collision(right_block, game)),

            #current moving direction
            dir_left,
            dir_right,
            dir_up,
            dir_down,

            #food locations

            apple.x < head.x, #food left
            apple.x > head.x,  #food right
            apple.y < head.y, #food up
            apple.y > head.y, #food down
        ]   
        return np.array(state, dtype=np.int32)

    def remember(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))

    def train_long_memory(self):
        if len(self.memory) > self.batch_size:
            mini_sample = random.sample(self.memory, self.batch_size)
        else:
            mini_sample = self.memory

        states, actions, rewards, next_states, dones = zip(*mini_sample)
        self.trainer.train_step(states, actions, rewards, next_states, dones)
        
    
    def train_short_memory(self, state, action, reward, next_state, done):
        self.trainer.train_step(state, action, reward, next_state, done)

    def translate_action(self, move: list):
        actions = ['straight', 'right', 'left']
        final_action = actions[ move.index(1) ]

        return final_action

    def get_action(self, state):

        self.epsilon = max(0, self.max_epsilon - self.n_games)
        final_move = [0,0,0]

        if random.randint(0, 200) < self.epsilon: #random move
            move = random.randint(0,2)
            final_move[move] = 1 

        else: #model move
            state0 = np.array(state, dtype = np.float32).reshape(1, -1)
            prediction = self.model.predict(state0)
            move = int(np.argmax(prediction))
            final_move[move] = 1    

        

        return final_move

def train():
    plot_scores = []
    plot_mean_scores = []
    total_score = 0
    record = 0

    agent = Agent()
    agent.n_games = 500
    game = Game()

    if os.path.exists("saved_model.pkl"):
        agent.model.load()

    while True:
        #get current state
        state_old = agent.get_state(game)

        #get next action
        action = agent.get_action(state_old)
        move = agent.translate_action(action)

        #perform move and get new state
        reward, done, score = game.play_next(action=move)
        
        #get the new state
        state_new = agent.get_state(game)

        #train the short memory
        agent.train_short_memory(state_old, action, reward, state_new, done)

        #remember
        agent.remember(state_old, action, reward, state_new, done)

        if done:
            #train long memory, plot result, reset game
            game.restart()
            agent.n_games += 1
            agent.train_long_memory()

            if score > record:
                record = score
                agent.model.save()
            
            print(f"Game: {agent.n_games}, score: {score} ,record: {record}")

            plot_scores.append(score)
            total_score += score
            mean_score = total_score / agent.n_games
            plot_mean_scores.append(mean_score)

            plot(plot_scores, plot_mean_scores)


if __name__ == "__main__":
    train()