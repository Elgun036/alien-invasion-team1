
import pygame
from settings import Settings
from ship import Ship
from pygame.sprite import Group
import game_functions as gf


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        pygame.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )

        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullets = Group()
        self.aliens = Group()
        self.score = 0
        self.score_font = pygame.font.SysFont(None, 48)
        gf.create_fleet(self)

        self.clock = pygame.time.Clock()

    def run_game(self):
        """Start the main game loop."""

        while True:
            gf.check_events(self)
            self.ship.update()
            gf.update_bullets(self)
            gf.update_aliens(self)
            gf.update_screen(self)

            self.clock.tick(self.settings.fps)


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()
