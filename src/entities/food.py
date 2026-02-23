import arcade
import random

BLOCK_SIZE = 40

class Food:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.respawn()

    def respawn(self):
        # max x = 1280 (32 blocks), max y = 720 (18 blocks)
        self.x = random.randint(0, 31) * BLOCK_SIZE + 20
        self.y = random.randint(0, 17) * BLOCK_SIZE + 20

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, 20, arcade.color.RED)