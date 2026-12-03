##################################################
# IMPORT LIBRARIES
##################################################

import pygame

import settings
from utils.helpers import load_image


##################################################
# BIRD CLASS
##################################################

class Bird:

    def __init__(self):


        ##################################################
        # LOAD IMAGE
        ##################################################

        self.image = load_image(
            "assets/images/bird.png",
            (settings.BIRD_WIDTH, settings.BIRD_HEIGHT)
        )

        ##################################################
        # CREATE RECTANGLE
        ##################################################

        self.rect = self.image.get_rect()

        self.rect.x = settings.BIRD_START_X
        self.rect.y = settings.BIRD_START_Y

        ##################################################
        # MOVEMENT VARIABLES
        ##################################################

        self.velocity = 0

    ##################################################
    # UPDATE BIRD
    ##################################################

    def update(self):

        self.velocity += settings.GRAVITY


        self.rect.y += self.velocity

    ##################################################
    # JUMP
    ##################################################

    def jump(self):
        #print("JUMP")

        self.velocity = settings.JUMP_FORCE

    ##################################################
    # DRAW
    ##################################################

    def draw(self, screen):

        screen.blit(self.image, self.rect)