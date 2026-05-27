""" Main game module"""

#Standart imports
import pygame

#Local imports
from hero import Hero
from settings import Configuration as Config
import game_functions as gf


def run_game():
    """main game function"""
    config = Config()
    pygame.init()
    screen = pygame.display.set_mode(
                                    (config.screen_height, 
                                    config.screen_width)
                                     )
    pygame.display.set_caption("PCC12_Tasks")
    
    hero = Hero(screen)

    # Launch main game cycle.
    while True:
        gf.check_events()
        gf.update_screen(config, hero, screen)
run_game()
