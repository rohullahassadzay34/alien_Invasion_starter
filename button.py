import pygame.font
from typing import TYPE_CHECKING
from settings import Settings
if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal


class Button:
    """Represent an interactive button in the game's user interface."""
    def __init__(self, game: 'AlienInvasion', msg):
        """Initialize the button's dimensions, position, font, and message."""        
        self.game = game
        self.screen = game.screen
        self.bounderies = game.screen.get_rect()
        self.settings = game.settings

        self.font = pygame.font.Font(self.settings.font_file, 
                                     self.settings.button_font_size )
        self.rect = pygame.Rect(0,0, self.settings.button_w, self.settings.button_h)
        self.rect.center = self.bounderies.center
        self._prep_msg(msg)

    def _prep_msg (self, msg):
        """Render the button's message and center it within the button."""
        self.msg_image = self.font.render(msg, True, self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def update_message(self, message):
        """Update the button's displayed message."""
        self._prep_msg(message)


    def draw(self):
        """Draw the button's background and message on the screen."""
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_cliked(self, mouse_pos):
        """Check whether the mouse position is inside the button.
        Args:
        mouse_pos: A tuple containing the mouse's x and y coordinates.
        Returns:
        True if the mouse position is inside the button, otherwise False.
        """
        return self.rect.collidepoint(mouse_pos)
