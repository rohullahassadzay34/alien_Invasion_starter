import pygame
from typing import TYPE_CHECKING
from settings import Settings
from alien import Alien
from enemy_arsenal import Enemy_Arsenal

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class AlienFleet:
    """Manage the creation and behavior of the alien fleet."""

    def __init__(self, game: 'AlienInvasion'):
        """Initialize fleet settings, the sprite group, and the initial fleet."""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame. sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed
        self.arsenal = Enemy_Arsenal(game)

        self.create_fleet()

    def create_fleet(self):
        """Calculate fleet dimensions and offsets and create the alien formation."""
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_w
        screen_h = self.settings.screen_h

        fleet_w, fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)
        x_offset, y_offset = self.calculate_offset(alien_w, alien_h, screen_w, fleet_w, fleet_h)

        self._create_rectangle_fleet(alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)

    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        """Create a rectangular alien formation with spacing between aliens."""
        for row in range(fleet_h):
            for col in range(fleet_w):
                current_x = alien_w * col + x_offset
                current_y = alien_h * row + y_offset
                if col % 2 == 0 or row % 2 == 0: 
                    continue
                self._create_alien(current_x, current_y)

    def calculate_offset(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        """Calculate the horizontal and vertical offsets needed to center the fleet.
            Returns:
            A tuple containing the x and y offsets.
            """
        half_screen = self.settings.screen_h // 2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h
        x_offset = int((screen_w - fleet_horizontal_space) // 2)
        y_offset = int((half_screen - fleet_vertical_space) // 2)
        return x_offset,y_offset

    def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
        """Calculate the fleet's grid dimensions based on alien and screen sizes.
            Returns:
            A tuple containing the number of columns and rows in the fleet grid.
        """
        fleet_w = (screen_w // alien_w)
        fleet_h = ((screen_h/2)// alien_h)
        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        if (fleet_h % 2 ==0):
            fleet_h -= 1
        else:
            fleet_h -= 2

        return int(fleet_w), int(fleet_h)
    

    def _create_alien(self, current_x = int, current_y = int):
        """Create an alien at the specified coordinates and add it to the fleet."""
        new_alien = Alien(self, current_x, current_y)
        self.fleet.add(new_alien)



    def _check_fleet_edges(self):
        """Check whether an alien reaches a screen edge and change fleet direction."""
        alein: Alien
        for alien in self.fleet:
            if alien.check_edges():
                self._drop_alien_fleet()
                self.fleet_direction *= -1                
                break



    def _drop_alien_fleet(self):
        """Move every alien in the fleet downward by the configured drop distance."""
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed



    def update_fleet(self):
        """Check fleet boundaries and update all alien positions."""        
        self._check_fleet_edges() 
        self.fleet.update()
        self.arsenal.update_arsenal()
        self.arsenal.fire_bullet(self.fleet)


    def draw(self):
        """Draw all aliens in the fleet on the screen."""
        alien = 'Alien'
        for alien in self.fleet:
            alien.draw_alien()
        self.arsenal.draw()


    def check_collisions(self, other_group):
        """Detect collisions between the alien fleet and another sprite group.
            Args:
            other_group: The sprite group to check for collisions.
            Returns:
            A dictionary mapping collided aliens to the sprites they collided with.
            Remove collided sprites from both groups.
        """
        return pygame.sprite.groupcollide(self.fleet, other_group, True, True)

    def check_fleet_bottom(self):
        """Return True if any alien reaches the bottom of the screen."""
        alien: Alien
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False

    def check_destroyed_status(self):
        """Return True if all aliens have been removed from the fleet."""
        return not self.fleet

    