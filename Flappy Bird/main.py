##################################################
# IMPORT LIBRARIES
##################################################

import pygame
import random
import settings

from classes.Bird import Bird
from utils.helpers import load_image
from classes.pippe import Pipe


##################################################
# INITIALIZE PYGAME
##################################################

pygame.init()

##################################################
# CREATE GAME FONT
##################################################

font = pygame.font.SysFont("Arial", 40)

game_over_font = pygame.font.SysFont(
    "Arial",
    70,
    bold=True
)


##################################################
# CREATE GAME WINDOW
##################################################

screen = pygame.display.set_mode(
    (settings.WIDTH, settings.HEIGHT)
)

pygame.display.set_caption(settings.TITLE)


##################################################
# LOAD GAME ASSETS
##################################################

background = load_image(
    "assets/images/background.png",
    (settings.WIDTH, settings.HEIGHT)
)


##################################################
# CREATE GAME OBJECTS
##################################################

bird = Bird()

pipes = []

pipes.append(
    Pipe(
        settings.WIDTH,
        random.randint(200, 400)
    )
)

##################################################
#  GAME STATE
##################################################
game_active = True
score = 0


##################################################
# MAIN GAME LOOP
##################################################

clock = pygame.time.Clock()
running = True

pipe_timer = pygame.time.get_ticks()


while running:


    ##################################################
    # HANDLE EVENTS
    ##################################################

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE]:

            bird.jump()



    ##################################################
    # CREATE NEW PIPE
    ##################################################

    if game_active:
        current_time = pygame.time.get_ticks()


        if current_time - pipe_timer >= settings.PIPE_SPAWN_TIME:


            pipes.append(

                Pipe(

                    settings.WIDTH,

                    random.randint(200, 400)

                )

            )


            pipe_timer = current_time



    ##################################################
    # UPDATE GAME
    ##################################################

    if game_active:
        bird.update()


        for pipe in pipes:
            
            pipe.update()
            
            if bird.rect.colliderect(pipe.top_rect):
                game_active = False
            if bird.rect.colliderect(pipe.bottom_rect):
                game_active = False
                
            if not pipe.passed and bird.rect.left > pipe.top_rect.right:
                score += 1

                pipe.passed = True
            




    ##################################################
    # REMOVE OFF-SCREEN PIPES
    ##################################################

    pipes = [

        pipe

        for pipe in pipes

        if pipe.top_rect.right > 0

    ]



    ##################################################
    # DRAW OBJECTS
    ##################################################

    screen.blit(
        background,
        (0, 0)
    )


    bird.draw(screen)


    for pipe in pipes:

        pipe.draw(screen)
        
    ##################################################
    # DRAW SCORE
    ##################################################

    score_text = font.render(
        f"Score : {score}",
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (20, 20))
    
    ##################################################
    # DRAW GAME OVER
    ##################################################

    if not game_active:

        game_over_text = game_over_font.render(
            "GAME OVER",
            True,
            (255, 50, 50)
        )

        text_rect = game_over_text.get_rect(
            center=(
                settings.WIDTH // 2,
                settings.HEIGHT // 2
            )
        )

        screen.blit(
            game_over_text,
            text_rect
        )
        
    ##################################################
    # DRAW RESTART MESSAGE
    ##################################################

    restart_text = font.render(
        "Press SPACE to Restart",
        True,
        (255,255,255)
    )

    restart_rect = restart_text.get_rect(
        center=(
            settings.WIDTH//2,
            settings.HEIGHT//2 + 70
        )
    )

    screen.blit(
        restart_text,
        restart_rect
    )



    ##################################################
    # UPDATE DISPLAY
    ##################################################

    pygame.display.flip()



    ##################################################
    # LIMIT FPS
    ##################################################

    clock.tick(settings.FPS)



##################################################
# EXIT GAME
##################################################

pygame.quit()