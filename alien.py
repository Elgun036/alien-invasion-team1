import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Create and manage an alien."""

    def __init__(self, ai_game):
        super().__init__()

        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.Surface((50, 40))
        self.image.fill((40, 200, 80))

        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def update(self):
        self.x += self.settings.alien_speed
        self.rect.x = self.x

    def check_edges(self):
        screen_rect = self.screen.get_rect()

        return (
            self.rect.right >= screen_rect.right
            or self.rect.left <= 0
        )