import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # update screen
        screen.fill("black")
        ## --- after filling the background - AKA : First action of the frame

        updatable.update(dt)
        for to_be_drawn in drawable: 
            to_be_drawn.draw(screen)


        ## --- before flipping to the last frame - AKA : Last action of the frame
        pygame.display.flip()

        # synchronise screen to game framerate
        dt = clock.tick(60.0) / 1000


if __name__ == "__main__":
    main()
