import numpy as np
from sklearn.neural_network import MLPRegressor
from typing import List
import joblib
import os

class NNModel:

    def __init__(self, lr: float, hidden_layers : List[int] ):

        self.model = MLPRegressor(
            hidden_layer_sizes= (*hidden_layers,),
            activation= 'relu',
            solver= 'adam',
            learning_rate_init= lr,
            max_iter=1,
            warm_start= True,
            random_state= 42
        )

        self.model_path = 'saved_model.pkl'
        
        self.is_fitted = False

    def predict(self, state):

        state = np.asarray(state, dtype= np.float32)

        #ensure 2d

        if state.ndim == 1:
            state = state.reshape(1, -1)

        if not self.is_fitted:
            return np.zeros((state.shape[0], 3))
        
        return self.model.predict(state)

    def train(self, states, targets):
        states = np.asarray(states, dtype= np.float32)
        targets = np.asarray(targets, dtype= np.float32)

        self.model.partial_fit(states, targets)

        self.is_fitted = True

    def save(self):
        joblib.dump(
            {
                'model' : self.model,
                'fitted' : self.is_fitted
            },
            self.model_path
        )

        print("saved model: ", self.model_path)

    def load(self):
        data = joblib.load(self.model_path)

        self.model = data['model']
        self.is_fitted = data['fitted']

        print("loaded model: ", self.model_path)


class QTrainer:

    def __init__(self, model:NNModel, lr, gamma):
        self.model = model
        self.lr = lr
        self.gamma = gamma

    def train_step(self, state, action, reward, next_state, done):

        state = np.asarray(state, dtype= np.float32)
        action = np.asarray(action, dtype= np.float32)
        reward = np.asarray(reward, dtype= np.float32)
        next_state = np.asarray(next_state, dtype= np.float32)
        done = np.asarray(done, dtype= np.float32)

        #single experience
        if state.ndim == 1:
            state = state.reshape(1, -1)
            action = action.reshape(1, -1)
            next_state = next_state.reshape(1,-1)
            reward =  reward.reshape(1)
            done = done.reshape(1)

        
        #current q values
        predictions = self.model.predict(state)

        #next q values
        next_predictions = self.model.predict(next_state)

        #target q values

        targets = predictions.copy()

        for idx in range(len(state)):
            target = reward[idx]

            if not done[idx]:
                #using the bellman equation

                target+= self.gamma * np.max(next_predictions[idx])

            action_idx = np.argmax(action[idx])

            targets[idx][action_idx] = target

        self.model.train(state, targets)