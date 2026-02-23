import arcade

from entitties.snake import Snake
from entitties.food import Food

class GameView(arcade.View):
    """
    Main application class.
      """

    def __init__(self):
        super().__init__()

        self.background_color = arcade.color.WHITE
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def reset(self):
        """Reset the game to the initial state."""
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def on_draw(self):
        """
        Render the screen.
        """
        self.clear()
        self.snake.draw()
        self.food.draw()

    def on_update(self, delta_time):
        """
        All the logic to move, and the game logic goes here.
        Normally, you'll call update() on the sprite lists that
        need it.
        """
        if self.game_over:
            return

        self.snake.update(delta_time, self.food)
        
        if self.snake.over:
            self.game_over = True

    def on_key_press(self, key, key_modifiers):
        """
        Called whenever a key on the keyboard is pressed.

        For a full list of keys, see:
        https://api.arcade.academy/en/latest/arcade.key.html
        """
        self.snake.on_key_press(key, key_modifiers)

    def on_key_release(self, key, key_modifiers):
        """
        Called whenever the user lets off a previously pressed key.
        """
        self.snake.on_key_release(key, key_modifiers)