import pygame, sys
from logger import log_state, log_event
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    starting_x = SCREEN_WIDTH / 2
    starting_y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(starting_x, starting_y)
    asteroidfield = AsteroidField()



    while(True):
        log_state()
        screen.fill("black")

        updatable.update(dt)

        # Check for any collisions
        for asteroid in asteroids:

            # Player-Asteroid collisions
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            # Shot-Asteroid collisions
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()


        for object in drawable:
            object.draw(screen)

        pygame.display.flip()

        # Check if User exited Game Window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Game Tick time in seconds
        dt = game_clock.tick(60) / 1000



if __name__ == "__main__":
    main()
