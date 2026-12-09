from pathlib import Path
import json
from typing import TYPE_CHECKING
from settings import Settings
if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
class GameStats():
    """Manage gameplay statistics and persistent high scores."""

    def __init__(self, game: 'AlienInvasion'):
        """Initialize game statistics and load the saved high score."""
        self.game = game
        self.settings =  game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats() 

    def init_saved_scores(self):
        """Load the high score from a JSON file or initialize it to zero."""
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.stat().st_size > 0:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else: 
            self.hi_score = 0
            self.save_scores()


    def save_scores(self):
        """Save the current high score to a JSON file."""
        scores = {
            'hi_score' : self.hi_score
        }
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File not found: {e}')

    def reset_stats(self):
        """Reset the current score, remaining ships, and level for a new game."""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update(self, collisions):
        """Update the current score, maximum score, and high score after collisions."""
        self._update_score(collisions)

        self._update_max_score ()
        self._update_hi_score()

    def _update_max_score(self):
        """Update the maximum session score if the current score exceeds it."""
        if self.score > self.max_score:
            self.max_score = self.score
 
    def _update_hi_score(self):
        """Update and save the high score if the current score exceeds it."""
        if self.score > self.hi_score:
            self.hi_score = self.score
            self.save_scores()
        

    def _update_score(self, collisions):
        """Increase the current score for each alien involved in a collision."""
        for alien in collisions.values():
            self.score += self.settings.alien_points
        
    def update_level(self):
        """Increase the current game level by one."""
        self.level += 1

        