import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class HUD:
    """Display gameplay statistics, weapon modes, start screen controls, and game-over information."""

    def __init__(self, game: "AlienInvasion"):
        """Initialize HUD resources, fonts, score displays, and life indicators."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()
        self.game_stats = game.game_stats

        self.font = pygame.font.Font(
            self.settings.font_file, self.settings.HUD_font_size
        )
        self.title_font = pygame.font.Font(self.settings.font_file, 40)

        self.padding = 20
        self.update_scores()
        self._setup_life_image()
        self.update_level()
        self.update_weapon_mode()

    def _setup_life_image(self):
        """Load and scale the ship image used to represent remaining lives."""
        self.life_image = pygame.image.load(self.settings.ship_file)
        self.life_image = pygame.transform.scale(
            self.life_image, (self.settings.ship_w, self.settings.ship_h)
        )
        self.life_rect = self.life_image.get_rect()

    def update_weapon_mode(self):
        """Update the displayed weapon mode."""
        weapon_modes = {1: "Single Gun", 2: "Double Gun", 3: "Shot Gun"}
        current_mode = self.game.ship.arsenal.current_firing_mode
        weapon_mode = weapon_modes[current_mode]
        self.weapon_image = self.font.render(
            weapon_mode, True, self.settings.text_color, None
        )
        self.weapon_image_rect = self.weapon_image.get_rect()
        self.weapon_image_rect.left = self.boundaries.left + self.padding
        self.weapon_image_rect.bottom = self.boundaries.bottom - self.padding

    def update_scores(self):
        """Refresh the current score, maximum score, and high score displays."""
        self._update_max_score()
        self._update_score()
        self._update_hi_score()

    def _update_score(self):
        """Render and position the current score on the screen."""
        score_str = f"Score: {self.game_stats.score: ,.0f}"
        self.score_image = self.font.render(
            score_str, True, self.settings.text_color, None
        )
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding

    def _update_max_score(self):
        """Render and position the maximum session score on the screen."""
        max_score_str = f"Max-Score: {self.game_stats.max_score: ,.0f}"
        self.max_score_image = self.font.render(
            max_score_str, True, self.settings.text_color, None
        )
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding

    def _update_hi_score(self):
        """Render and position the saved high score on the screen."""
        hi_score_str = f"Hi-Score: {self.game_stats.hi_score: ,.0f}"
        self.hi_score_image = self.font.render(
            hi_score_str, True, self.settings.text_color, None
        )
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self):
        """Render and position the current game level on the screen."""
        level_str = f"Level: {self.game_stats.level: ,.0f}"
        self.level_image = self.font.render(
            level_str, True, self.settings.text_color, None
        )
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = self.life_rect.bottom + self.padding

    def _draw_lives(self):
        """Draw ship icons representing the player's remaining lives."""
        current_x = self.padding
        current_y = self.padding
        for _ in range(self.game_stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding

    def draw_inactive_screen(self):
        """Display the start screen with controls or the game-over screen
        along with final gameplay statistics.
        """

        if self.game_stats.ships_left == 0:
            game_title = "GAME OVER"
            game_title_image = self.title_font.render(game_title, True, (255, 0, 0))
            game_title_image_rect = game_title_image.get_rect()
            game_title_image_rect.center = (
                self.boundaries.centerx,
                self.boundaries.centery - 140,
            )
            self.screen.blit(game_title_image, game_title_image_rect)
            self._draw_centered_text(f"Final Score: {self.game_stats.score:,}", 480)
            self._draw_centered_text(f"Level Reached: {self.game_stats.level}", 520)
            self._draw_centered_text(f"High Score: {self.game_stats.hi_score:,}", 560)
            self._draw_centered_text("Q: Quit", 600)
        else:
            game_title = "ALIEN INVASION"
            game_title_image = self.title_font.render(
                game_title, True, self.settings.text_color
            )
            game_title_image_rect = game_title_image.get_rect()
            game_title_image_rect.center = (
                self.boundaries.centerx,
                self.boundaries.centery - 140,
            )
            self.screen.blit(game_title_image, game_title_image_rect)
            self._draw_centered_text("Arrow Keys: Move", 480)
            self._draw_centered_text("Space: Fire", 520)
            self._draw_centered_text("1, 2, 3: Select Weapon", 560)
            self._draw_centered_text("Q: Quit", 600)

    def _draw_centered_text(self, text: str, y: int):
        """Render and draw horizontally centered text."""
        image = self.font.render(text, True, self.settings.text_color)
        image_rect = image.get_rect()
        image_rect.center = (self.boundaries.centerx, y)
        self.screen.blit(image, image_rect)

    def draw(self):
        """Draw scores, current level, weapon mode, and remaining lives."""
        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.weapon_image, self.weapon_image_rect)

        self._draw_lives()
