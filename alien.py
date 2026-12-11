import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING
import math
import random

if TYPE_CHECKING:
    from alien_fleet import AlienFleet


class Alien(Sprite):
    """Represent an individual alien in the alien fleet."""
    def __init__(self, fleet: 'AlienFleet', x: float, y: float):
        """Initialize the alien's image, starting position, and fleet reference."""
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image, (self.settings.alien_w, self.settings.alien_h))

        self.movement_type = random.choice(['standered', 'wave'])
        self.phase = 0.0
        
        self.rect = self.image.get_rect()
        self.rect.x = x 
        self.rect.y = y
        
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)

    def update(self):
        """Update the alien's position based on the fleet's speed and direction."""
        # Updating the postion of the ship
        temp_speed = self.settings.fleet_speed
        

        #if self.check_edges():
            #self.settings.fleet_direction *= -1
            #self.y += self.settings.fleet_drop_speed 
                
        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = self.x
        if self.movement_type == 'wave':
            self.phase += self.settings.alien_wave_speed
            vertical_offset = math.sin(self.phase) * self.settings.alien_wave_amplitude
            self.rect.y = int(self.y + vertical_offset)
        else:
            self.rect.y = int(self.y)

    def check_edges(self):
        """Return True if the alien reaches either horizontal screen boundary."""
        return(self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)

    def draw_alien(self):
        """Draw the alien at its current position on the screen."""
        self.screen.blit(self.image, self.rect)