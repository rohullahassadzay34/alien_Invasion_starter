import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Bullet(Sprite):
    """Represent player projectiles with configurable horizontal velocity and starting positions."""

    def __init__(self, game: "AlienInvasion", velocity_x=0, offset_x=0):
        """Initialize the bullet's appearance and starting position."""
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.bullet_w, self.settings.bullet_h)
        )
        self.velocity_x = velocity_x

        self.rect = self.image.get_rect()
        self.rect.midtop = game.ship.rect.midtop
        self.rect.x += offset_x
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)

    def update(self):
        """Update the bullet's horizontal and vertical positions."""
        self.y -= self.settings.bullet_speed
        self.x += self.velocity_x
        self.rect.y = self.y
        self.rect.x = self.x

    def draw(self):
        """Draw the bullet at its current position."""
        self.screen.blit(self.image, self.rect)
