import pygame
import random

pygame.init()

# Colors
green = (173, 204, 96)
dark_green = (43, 51, 24)
red = (255, 0, 0)
black = (0, 0, 0)
white = (255, 255, 255)
blue = (50, 100, 255)

# Creating window
screen_width = 900
screen_height = 600
gameWindow = pygame.display.set_mode((screen_width, screen_height))

# Game Title
pygame.display.set_caption("Classic Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("comicsansms", 40)

# Load background
background = pygame.image.load("grid_bg.png")  # Use a checkered background
grid_size = 30  # Grid cell size

# Load sound effects
eat_sound = pygame.mixer.Sound("eat.wav")
game_over_sound = pygame.mixer.Sound("gameover.wav")

def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    gameWindow.blit(screen_text, [x, y])

def plot_snake(gameWindow, snk_list, snake_size):
    for i, (x, y) in enumerate(snk_list):
        if i == len(snk_list) - 1:
            pygame.draw.circle(gameWindow, blue, (x + snake_size // 2, y + snake_size // 2), snake_size // 2)
            pygame.draw.circle(gameWindow, white, (x + snake_size // 3, y + snake_size // 3), 5)  # Eye
            pygame.draw.circle(gameWindow, black, (x + snake_size // 3, y + snake_size // 3), 2)  # Pupil
        else:
            pygame.draw.circle(gameWindow, blue, (x + snake_size // 2, y + snake_size // 2), snake_size // 2)

def welcome():
    exit_game = False
    while not exit_game:
        gameWindow.blit(background, (0, 0))
        text_screen("Welcome to Snake Game", black, 250, 250)
        text_screen("Press Space Bar To Play", black, 230, 300)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    gameloop()

        pygame.display.update()
        clock.tick(60)

def gameloop():
    exit_game = False
    game_over = False
    snake_x, snake_y = 100, 100
    velocity_x, velocity_y = 0, 0
    snk_list = []
    snk_length = 1

    try:
        with open("hiscore.txt", "r") as f:
            hiscore = int(f.read())
    except FileNotFoundError:
        hiscore = 0

    food_x = random.randint(1, screen_width // grid_size - 1) * grid_size
    food_y = random.randint(1, screen_height // grid_size - 1) * grid_size
    score = 0
    init_velocity = 3
    snake_size = grid_size
    fps = 120

    while not exit_game:
        if game_over:
            gameWindow.blit(background, (0, 0))
            text_screen("Game Over! Press Enter to Restart", red, 150, 250)
            text_screen(f"Final Score: {score}", black, 350, 300)

            with open("hiscore.txt", "w") as f:
                f.write(str(hiscore))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0

            snake_x += velocity_x
            snake_y += velocity_y

            # Food collision
            if abs(snake_x - food_x) < snake_size and abs(snake_y - food_y) < snake_size:
                score += 10
                eat_sound.play()
                food_x = random.randint(1, screen_width // grid_size - 1) * grid_size
                food_y = random.randint(1, screen_height // grid_size - 1) * grid_size
                snk_length += 1
                if score > hiscore:
                    hiscore = score

            gameWindow.blit(background, (0, 0))
            text_screen(f"Score: {score}  Hiscore: {hiscore}", white, 5, 5)
            pygame.draw.circle(gameWindow, red, (food_x + snake_size // 2, food_y + snake_size // 2), snake_size // 2)
            pygame.draw.circle(gameWindow, black, (food_x + snake_size // 2, food_y + snake_size // 2), 3)  # Apple shadow

            head = [snake_x, snake_y]
            snk_list.append(head)
            if len(snk_list) > snk_length:
                del snk_list[0]

            if head in snk_list[:-1] or snake_x < 0 or snake_x >= screen_width or snake_y < 0 or snake_y >= screen_height:
                game_over_sound.play()
                game_over = True

            plot_snake(gameWindow, snk_list, snake_size)

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

welcome()
