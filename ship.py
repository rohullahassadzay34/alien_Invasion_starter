import pygame
from typing import TYPE_CHECKING
from settings import Settings
if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class Ship:
    """Represent the player's ship and manage its behavior."""
    
    def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal'):
        """Initialize the ship, its position, and its arsenal."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()

        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image, (self.settings.ship_w, self.settings.ship_h))

        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.arsenal = arsenal

    def _center_ship(self):
        """Position the ship at the bottom center of the screen."""
        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)


    def update(self):
        """Update the ship's movement and active projectiles."""
        self._update_ship_movement()
        self.arsenal.update_arsenal()

    def _update_ship_movement(self):
        """Update the ship's horizontal position based on movement flags."""
        # Updating the postion of the ship
        temp_speed = self.settings.ship_speed
        if self.moving_right and self.rect.right < self.boundaries.right:
            self.x += temp_speed
        if self.moving_left and self.rect.left > self.boundaries.left:
            self.x -= temp_speed

        self.rect.x = self.x


    def draw (self):
        """Draw the ship at its current position."""
        self.screen.blit(self.image, self.rect) 

    def fire(self):
        """Attempt to fire a bullet and return whether firing succeeded."""
        return self.arsenal.fire_bullet()
    

    def check_collisions(self, other_group):
        """Check for collisions between the ship and a sprite group.
        Arguments:
        other_group: The sprite group to check for collisions.
        Returns:
        True if a collision occurs, otherwise False.
        Recenter the ship when a collision is detected.
        """
        if pygame.sprite.spritecollideany(self, other_group):
            self._center_ship()
            return True
        return False