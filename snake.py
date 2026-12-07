from blocks import Block
from config import config

class Snake:
    def __init__(self, head_x, head_y):
        self.head = Block(color= config.BLUE,x = head_x, y = head_y)
        self.body = [self.head]
        self.direction = 'right'

        def _remove_tail(self):
            self.body.pop()

        def _get_new_block(self, x, y):
            return Block(color = config.colors.GREEN, x = x, y = y)

        def eat(self):
            last_block = self.body[-1]
            last_x = last_block.x 
            last_y = last_block.y

            new_x, new_y = 0,0

            if self.direction == 'up':
                new_x = last_x
                new_y = last_y + config.BLOCK_SIZE
            if self.direction == 'down':
                new_x = last_x
                new_y = last_y - config.BLOCK_SIZE
            if self.direction == 'left':
                new_x = last_x + config.BLOCK_SIZE
                new_y = last_y 
            if self.direction == 'right':
                new_x = last_x - config.BLOCK_SIZE
                new_y = last_y 

            self.body.append(Block(color= config.colors.GREEN, x = new_x, y = new_y))

        def move_forward(self, grow = False):
            '''shift head, move tail block at previous head position'''
            x_old = self.head.x
            y_old = self.head.y

            x_new, y_new = x_old, y_old

            if self.dir == 'up':
                y_new -= config.BLOCK_SIZE
            if self.dir == 'down':
                y_new += config.BLOCK_SIZE
            if self.dir == 'left':
                x_new -= config.BLOCK_SIZE
            if self.dir == 'right':
                x_new += config.BLOCK_SIZE

            self.head.x = x_new
            self.head.y = y_new

            tail = self.body[-1]
            x_tail_old , y_tail_old = tail.x, tail.y

            tail.x, tail.y = x_old, y_old
            self.body.insert(1, tail)

            self.body.pop()

            if grow:
                self.body.append(self._get_new_block(x_tail_old, y_tail_old))




            
        def move_up(self):
            self.head = Block()

        def move_down(self):
            pass

        def move_right(self):
            pass

        def move_left(self):
            pass