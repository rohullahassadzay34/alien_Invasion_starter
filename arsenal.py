import pygame
from bullet import Bullet
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    

class Arsenal:
    """Manage the ship's active projectiles."""
    def __init__(self, game:'AlienInvasion'):
        """Initialize the sprite group used to store bullets."""
        self.game = game 
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()


    def update_arsenal(self):
        """Update active bullets and remove offscreen projectiles."""
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """Remove bullets that have completely passed the top of the screen."""
        for bullet in self.arsenal.copy():
            if bullet.rect.bottom <= 0:
                self.arsenal.remove(bullet)

    def draw(self):
        """Draw all active bullets on the screen."""
        for bullet in self.arsenal:
            bullet.draw()

    def fire_bullet(self):
        """Create and store a bullet if the projectile limit allows.
            Returns:
            True if a bullet was fired, otherwise False.
        """
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True
        return False
         
