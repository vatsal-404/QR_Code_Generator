import pygame
import time
import random

pygame.init()

# Colors
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Screen dimensions
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Turn-Based Snake Game")

# Clock and speed
clock = pygame.time.Clock()
snake_speed = 15
snake_block = 10

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# Function to display the score
def display_score(player, score, x, y):
    value = score_font.render(f"Player {player} Score: {score}", True, yellow)
    screen.blit(value, [x, y])

# Function to draw the snake
def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, green, [x[0], x[1], snake_block, snake_block])

# Function to display a message
def message(msg, color, x, y):
    mesg = font_style.render(msg, True, color)
    screen.blit(mesg, [x, y])

# Single-player turn function
def player_turn(player_number):
    # Initial snake position
    x = width / 2
    y = height / 2

    # Snake movement variables
    x_change = 0
    y_change = 0

    # Snake body and length
    snake_list = []
    length_of_snake = 1

    # Food position
    food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    food_y = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    game_over = False

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        # Update the snake's position
        x += x_change
        y += y_change

        # Check for collisions with boundaries
        if x >= width or x < 0 or y >= height or y < 0:
            game_over = True

        # Check for self-collision
        for segment in snake_list[:-1]:
            if segment == [x, y]:
                game_over = True

        # Draw game elements
        screen.fill(black)
        pygame.draw.rect(screen, red, [food_x, food_y, snake_block, snake_block])

        # Update snake body
        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        draw_snake(snake_block, snake_list)
        display_score(player_number, length_of_snake - 1, 10, 10)

        pygame.display.update()

        # Check if snake eats the food
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            food_y = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            length_of_snake += 1

        clock.tick(snake_speed)

    return length_of_snake - 1

# Main game function
def game_loop():
    screen.fill(blue)
    message("Player 1, Press Space to Start", yellow, width / 4, height / 2)
    pygame.display.update()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

    # Player 1 turn
    score1 = player_turn(1)

    screen.fill(blue)
    message("Player 2, Press Space to Start", yellow, width / 4, height / 2)
    pygame.display.update()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

    # Player 2 turn
    score2 = player_turn(2)

    # Determine the winner
    screen.fill(blue)
    if score1 > score2:
        message("Player 1 Wins!", green, width / 3, height / 3)
    elif score2 > score1:
        message("Player 2 Wins!", green, width / 3, height / 3)
    else:
        message("It's a Tie!", green, width / 3, height / 3)

    message("Press C to Play Again or Q to Quit", red, width / 6, height / 2)
    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    waiting = False
                    pygame.quit()
                    quit()
                if event.key == pygame.K_c:
                    game_loop()

game_loop()
