import pygame
from bullet import Bullet
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Arsenal:
    """Manage player projectiles, three selectable firing modes, and projectile capacity."""

    def __init__(self, game: "AlienInvasion"):
        """Initialize the sprite group used to store bullets."""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        self.current_firing_mode = 1

    def update_arsenal(self):
        """Update active bullets and remove offscreen projectiles."""
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """Remove bullets that have completely passed the top of the screen."""
        for bullet in self.arsenal.copy():
            if (
                bullet.rect.bottom <= 0
                or bullet.rect.right <= 0
                or bullet.rect.left >= self.settings.screen_w
            ):
                self.arsenal.remove(bullet)

    def draw(self):
        """Draw all active bullets on the screen."""
        for bullet in self.arsenal:
            bullet.draw()

    def fire_bullet(self):
        """Fire projectiles according to the selected weapon mode.

        Respect the maximum number of active player projectiles.

        Returns:
        boolean: True if projectiles were fired, otherwise False.
        """
        if self.current_firing_mode == 1:
            if len(self.arsenal) < self.settings.bullet_amount:
                fired_bullet = Bullet(self.game)
                self.arsenal.add(fired_bullet)
                return True

        elif self.current_firing_mode == 2:
            if len(self.arsenal) + 2 <= self.settings.bullet_amount:
                for x in self.settings.offset_x:
                    fired_bullet = Bullet(self.game, offset_x=x)
                    self.arsenal.add(fired_bullet)
                return True

        elif self.current_firing_mode == 3:
            if len(self.arsenal) + 3 <= self.settings.bullet_amount:
                for vel in self.settings.bullet_velocity:
                    fired_bullet = Bullet(self.game, vel)
                    self.arsenal.add(fired_bullet)
                return True

        return False
