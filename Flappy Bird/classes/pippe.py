##################################################
# PIPE CLASS
##################################################

import pygame

import settings

from utils.helpers import load_image


##################################################
# PIPE OBJECT
##################################################

class Pipe:


    def __init__(self, x, gap_y):
        
        ##################################################
        # SCORE FLAG
        ##################################################

        self.passed = False


        ##################################################
        # LOAD PIPE IMAGE
        ##################################################

        self.image = load_image(
            "assets/images/pipe.png",
            (
                settings.PIPE_WIDTH,
                settings.PIPE_HEIGHT
            )
        )


        ##################################################
        # CREATE TOP PIPE
        ##################################################

        self.top_image = pygame.transform.flip(
            self.image,
            False,
            True
        )


        self.top_rect = self.top_image.get_rect()

        self.top_rect.x = x

        self.top_rect.bottom = gap_y - settings.PIPE_GAP // 2



        ##################################################
        # CREATE BOTTOM PIPE
        ##################################################

        self.bottom_rect = self.image.get_rect()

        self.bottom_rect.x = x

        self.bottom_rect.top = gap_y + settings.PIPE_GAP // 2



    ##################################################
    # UPDATE PIPE POSITION
    ##################################################

    def update(self):

        self.top_rect.x -= settings.PIPE_SPEED

        self.bottom_rect.x -= settings.PIPE_SPEED



    ##################################################
    # DRAW PIPE
    ##################################################

    def draw(self, screen):

        screen.blit(
            self.top_image,
            self.top_rect
        )


        screen.blit(
            self.image,
            self.bottom_rect
        )