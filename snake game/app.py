import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Clock for controlling speed
clock = pygame.time.Clock()
FPS = 8  # Starting speed (slower)

# Snake settings
snake_block = 20

# Font
font_style = pygame.font.SysFont(None, 35)

def message(msg, color, y_offset=0):
    """Display message on screen"""
    mesg = font_style.render(msg, True, color)
    win.blit(mesg, [WIDTH/6, HEIGHT/3 + y_offset])

def gameLoop():
    # Initial snake position
    x1 = WIDTH/2
    y1 = HEIGHT/2
    x1_change = 0
    y1_change = 0

    snake_list = []
    length_of_snake = 1
    score = 0

    # Food position
    foodx = round(random.randrange(0, WIDTH - snake_block) / 20.0) * 20.0
    foody = round(random.randrange(0, HEIGHT - snake_block) / 20.0) * 20.0

    game_over = False

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = snake_block
                    x1_change = 0

        # Move snake
        x1 += x1_change
        y1 += y1_change

        # Check collision with walls
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_over = True

        # Draw screen
        win.fill(BLACK)

        # Draw food
        pygame.draw.rect(win, RED, [foodx, foody, snake_block, snake_block])

        # Snake body
        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # Check collision with self
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_over = True

        # Draw snake
        for segment in snake_list:
            pygame.draw.rect(win, GREEN, [segment[0], segment[1], snake_block, snake_block])

        # Display score
        score_text = font_style.render("Score: " + str(score), True, WHITE)
        win.blit(score_text, [0, 0])

        pygame.display.update()

        # Check if snake ate food
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, WIDTH - snake_block) / 20.0) * 20.0
            foody = round(random.randrange(0, HEIGHT - snake_block) / 20.0) * 20.0
            length_of_snake += 1
            score += 10

        # Gradual speed increase every 50 points
        clock.tick(FPS + score // 50)

    # Game Over screen
    win.fill(BLACK)
    message("Game Over! Score: " + str(score), RED)
    message("Press Y to Play Again or N to Exit", WHITE, 50)
    pygame.display.update()

    waiting_for_input = True
    while waiting_for_input:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_y:  # Yes → restart
                    waiting_for_input = False
                    gameLoop()  # Restart game
                elif event.key == pygame.K_n:  # No → exit
                    pygame.quit()
                    sys.exit()

# Start the game
gameLoop()
