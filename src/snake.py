import random, pygame, sys
from pygame.locals import *

FPS = 15
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CELL_SIZE = 20
GRID_WIDTH = int(WINDOW_WIDTH / CELL_SIZE)
GRID_HEIGHT = int(WINDOW_HEIGHT / CELL_SIZE)

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BACKGROUND_COLOR = (0, 0, 0)

UP = 'up'
DOWN = 'down'
LEFT = 'left'
RIGHT = 'right'
HEAD = 0

def main():
    global FPS_CLOCK, DISPLAY, FONT

    pygame.init()
    FPS_CLOCK = pygame.time.Clock()
    DISPLAY = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    FONT = pygame.font.Font('src/dlxfont.ttf', 12)
    pygame.display.set_caption('Snake')

    show_start_screen()
    while True:
        run_game()
        show_game_over_screen()

def run_game():
    x = 12
    y = 12
    coordinates = [{'x': x, 'y': y}, {'x': x - 1, 'y': y}, {'x': x - 2, 'y': y}]
    direction = RIGHT
    food = generate_food_position()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                terminate()
            elif event.type == KEYDOWN:
                if (event.key == K_LEFT or event.key == K_a) and direction != RIGHT:
                    direction = LEFT
                elif (event.key == K_RIGHT or event.key == K_d) and direction != LEFT:
                    direction = RIGHT
                elif (event.key == K_UP or event.key == K_w) and direction != DOWN:
                    direction = UP
                elif (event.key == K_DOWN or event.key == K_s) and direction != UP:
                    direction = DOWN
                elif event.key == K_ESCAPE:
                    terminate()

        if coordinates[HEAD]['x'] == -1 or coordinates[HEAD]['x'] == GRID_WIDTH or coordinates[HEAD]['y'] == -1 or coordinates[HEAD]['y'] == GRID_HEIGHT:
            return
        for body in coordinates[1:]:
            if body['x'] == coordinates[HEAD]['x'] and body['y'] == coordinates[HEAD]['y']:
                return

        if coordinates[HEAD]['x'] == food['x'] and coordinates[HEAD]['y'] == food['y']:
            food_sound = pygame.mixer.Sound('src/music.wav')
            food_sound.play()
            food = generate_food_position()
        else:
            del coordinates[-1]

        if direction == UP:
            new_head = {'x': coordinates[HEAD]['x'], 'y': coordinates[HEAD]['y'] - 1}
        elif direction == DOWN:
            new_head = {'x': coordinates[HEAD]['x'], 'y': coordinates[HEAD]['y'] + 1}
        elif direction == LEFT:
            new_head = {'x': coordinates[HEAD]['x'] - 1, 'y': coordinates[HEAD]['y']}
        elif direction == RIGHT:
            new_head = {'x': coordinates[HEAD]['x'] + 1, 'y': coordinates[HEAD]['y']}

        coordinates.insert(0, new_head)
        DISPLAY.fill(BACKGROUND_COLOR)
        draw_snake(coordinates)
        draw_food(food)
        draw_score(len(coordinates) - 3)
        pygame.display.update()
        FPS_CLOCK.tick(FPS)

def draw_snake(coords):
    for coord in coords:
        x = coord['x'] * CELL_SIZE
        y = coord['y'] * CELL_SIZE
        snake_segment = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(DISPLAY, GREEN, snake_segment)

def draw_food(food_pos):
    x = food_pos['x'] * CELL_SIZE
    y = food_pos['y'] * CELL_SIZE
    food_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(DISPLAY, RED, food_rect)

def draw_score(score):
    score_surf = FONT.render('Score: %s' % score, True, WHITE)
    score_rect = score_surf.get_rect()
    score_rect.topleft = (WINDOW_WIDTH - 625, 450)
    DISPLAY.blit(score_surf, score_rect)

def terminate():
    pygame.quit()
    sys.exit()

def generate_food_position():
    return {'x': random.randint(0, GRID_WIDTH - 1), 'y': random.randint(0, GRID_HEIGHT - 1)}

def show_start_screen():
    img = pygame.image.load('src/snake.png')
    img_x = 165
    img_y = 100

    while True:
        draw_info()

        if key_pressed():
            pygame.event.get()
            return
        pygame.display.update()
        DISPLAY.blit(img, (img_x, img_y))
        FPS_CLOCK.tick(FPS)

def draw_info():
    draw_text('Press any key to play', WINDOW_WIDTH / 2, 275)
    draw_text('Press Esc to quit', WINDOW_WIDTH / 2, 300)

def draw_text(text, x, y):
    text_surf = FONT.render(text, True, WHITE)
    text_rect = text_surf.get_rect()
    text_rect.center = (x, y)
    DISPLAY.blit(text_surf, text_rect)

def key_pressed():
    if len(pygame.event.get(QUIT)) > 0:
        terminate()

    key_up_events = pygame.event.get(KEYUP)
    if len(key_up_events) == 0:
        return None
    if key_up_events[0].key == K_ESCAPE:
        terminate()
    return key_up_events[0].key

def show_game_over_screen():
    game_over_font = pygame.font.Font('src/dlxfont.ttf', 45)
    game_over_surf = game_over_font.render('Game Over!', True, WHITE)
    game_over_rect = game_over_surf.get_rect()
    game_over_rect.midtop = (330, 50)

    DISPLAY.blit(game_over_surf, game_over_rect)
    draw_info()
    pygame.display.update()
    pygame.time.wait(500)
    key_pressed()

    while True:
        if key_pressed():
            pygame.event.get()
            return

main()