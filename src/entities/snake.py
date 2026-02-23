import arcade

BLOCK_SIZE = 40
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

class Snake:
    def __init__(self):
        self.direction = "right"
        self.next_direction = "right"        
        self.body = [(620, 380), (580, 380), (540, 380)]
        self.timer = 0.0
        self.move_delay = 0.15
        self.over = False

    def update(self, delta_time, food):
        self.timer += delta_time
        if self.timer >= self.move_delay:
            self.timer -= self.move_delay
            self.move()
            self.check_collision(food)
            
    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.body[0]

        if self.direction == "right":
            head_x += BLOCK_SIZE
        elif self.direction == "left":
            head_x -= BLOCK_SIZE
        elif self.direction == "up":
            head_y += BLOCK_SIZE
        elif self.direction == "down":
            head_y -= BLOCK_SIZE

        # Wrap around screen
        if head_x > SCREEN_WIDTH:
            self.over = True
        elif head_x < 0:
            self.over = True
            
        if head_y > SCREEN_HEIGHT:
            self.over = True
        elif head_y < 0:
            self.over = True

        self.body.insert(0, (head_x, head_y))
        self.body.pop()

    def draw(self):
        for index, (x, y) in enumerate(self.body):
            color = arcade.color.DARK_GREEN if index == 0 else arcade.color.GREEN
            arcade.draw_circle_filled(x, y, 20, color)

    def on_key_press(self, key, key_modifiers):
        if (key == arcade.key.LEFT or key == arcade.key.A) and self.direction != "right":
            self.next_direction = "left"
        elif (key == arcade.key.RIGHT or key == arcade.key.D) and self.direction != "left":
            self.next_direction = "right"
        elif (key == arcade.key.UP or key == arcade.key.W) and self.direction != "down":
            self.next_direction = "up"
        elif (key == arcade.key.DOWN or key == arcade.key.S) and self.direction != "up":
            self.next_direction = "down"
    
    def on_key_release(self, key, key_modifiers):
        pass
    
    def check_collision(self, food):
        head_x, head_y = self.body[0]
        if abs(head_x - food.x) < 5 and abs(head_y - food.y) < 5:
            self.grow()
            food.respawn()

    def grow(self):
        self.body.append(self.body[-1])