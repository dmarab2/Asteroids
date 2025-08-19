import sys
from constants import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from player import Player
import pygame

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    updatable_group = pygame.sprite.Group()
    draw_group = pygame.sprite.Group()
    asteroids_group = pygame.sprite.Group()
    shot_group = pygame.sprite.Group()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    Player.containers = (updatable_group, draw_group) 
    Asteroid.containers = (asteroids_group, updatable_group, draw_group)
    AsteroidField.containers = (updatable_group)
    Shot.containers = (shot_group, updatable_group, draw_group)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    while (True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable_group.update(dt)
        for asteroid in asteroids_group:
            if asteroid.collides(player):
                print("Game over!")
                sys.exit()
            for shot in shot_group:
                if shot.collides(asteroid):
                    shot.kill()
                    asteroid.split()
        for object in draw_group:
            object.draw(screen)
        pygame.display.flip()
        dt_sec = clock.tick(60)
        dt = dt_sec / 1000

if __name__ == "__main__":
    main()
