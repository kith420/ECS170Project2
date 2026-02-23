import random
import pygame
import math
import sys

# 1. Define Constants at the top level
SQUARESIZE = 100
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
P1COLOR = (255, 0, 0)
P2COLOR = (255, 255, 0)
ROW_COUNT = 6
COLUMN_COUNT = 7
width = COLUMN_COUNT * SQUARESIZE
height = (ROW_COUNT + 1) * SQUARESIZE
RADIUS = int(SQUARESIZE / 2 - 5)

# Initialize screen as None; it will be filled when the game starts
screen = None

class connect4Player(object):
    def __init__(self, position, seed=0, CVDMode=False):
        self.position = position
        self.opponent = None
        self.seed = seed
        random.seed(seed)
        if CVDMode:
            global P1COLOR, P2COLOR
            P1COLOR = (227, 60, 239)
            P2COLOR = (0, 255, 0)

    def play(self, env, move_dict):
        move_dict["move"] = -1

class humanConsole(connect4Player):
    def play(self, env, move_dict):
        move_dict['move'] = int(input('Select next move: '))
        while True:
            if 0 <= int(move_dict['move']) <= 6 and env.topPosition[int(move_dict['move'])] >= 0:
                break
            move_dict['move'] = int(input('Index invalid. Select next move: '))

class humanGUI(connect4Player):
    def play(self, env, move_dict):
        global screen
        # If screen isn't set, grab the surface created by main.py
        if screen is None:
            screen = pygame.display.get_surface()

        done = False
        while not done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.MOUSEMOTION:
                    pygame.draw.rect(screen, BLACK, (0, 0, width, SQUARESIZE))
                    posx = event.pos[0]
                    if self.position == 1:
                        pygame.draw.circle(screen, P1COLOR, (posx, int(SQUARESIZE / 2)), RADIUS)
                    else:
                        pygame.draw.circle(screen, P2COLOR, (posx, int(SQUARESIZE / 2)), RADIUS)
                pygame.display.update()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    posx = event.pos[0]
                    col = int(math.floor(posx / SQUARESIZE))
                    move_dict['move'] = col
                    done = True

class randomAI(connect4Player):
    def play(self, env, move_dict):
        possible = env.topPosition >= 0
        indices = [i for i, p in enumerate(possible) if p]
        move_dict['move'] = random.choice(indices)

class stupidAI(connect4Player):
    def play(self, env, move_dict):
        possible = env.topPosition >= 0
        indices = [i for i, p in enumerate(possible) if p]
        for pref in [3, 2, 1, 5, 6, 0]:
            if pref in indices:
                move_dict['move'] = pref
                return

class minimaxAI(connect4Player):
    def play(self, env, move_dict):
        pass

class alphaBetaAI(connect4Player):
    def play(self, env, move_dict):
        pass

# This block ensures the screen only initializes if you run players.py directly
if __name__ == '__main__':
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    print("Running local test mode...")