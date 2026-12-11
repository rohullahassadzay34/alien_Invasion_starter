from pathlib import Path


class Settings:
    """Store configuration settings for Alien Invasion."""

    def __init__(self):
        """Store game configuration, asset paths, gameplay parameters, and difficulty scaling."""
        self.name: str = "Alien Invasion"
        self.screen_w = 900
        self.screen_h = 700
        self.FPS = 60
        self.bg_file = Path.cwd() / "Assets" / "images" / "Starbasesnow.png"
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / "Assets" / "file" / "scores.json"

        self.ship_file = Path.cwd() / "Assets" / "images" / "ship2(no bg).png"
        self.ship_w = 60
        self.ship_h = 80

        self.bullet_file = Path.cwd() / "Assets" / "images" / "laserBlast.png"
        self.laser_sound = Path.cwd() / "Assets" / "sound" / "laser.mp3"
        self.impact_sound = Path.cwd() / "Assets" / "sound" / "impactSound.mp3"

        self.alien_file = Path.cwd() / "Assets" / "images" / "enemy_4.png"
        self.alien_w = 40
        self.alien_h = 40

        self.enemy_bullet_w = 8
        self.enemy_bullet_h = 20
        self.enemy_bullet_color = (255, 0, 0)

        self.fleet_direction = 1
        self.alien_wave_amplitude = 15
        self.alien_wave_speed = 0.05

        self.button_w = 410
        self.button_h = 50
        self.button_color = (0, 135, 50)

        self.text_color = (255, 255, 255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = (
            Path.cwd() / "Assets" / "Fonts" / "Silkscreen" / "Silkscreen-Bold.ttf"
        )

    def initialize_dynamic_settings(self):
        """Initialize gameplay settings that can change during the game."""
        self.ship_speed = 8
        self.starting_ship_count = 3

        self.bullet_speed = 7
        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_amount = 5

        self.enemy_bullet_speed = 5.0
        self.enemy_fire_interval = 1500
        self.enemy_bullet_amount = 5

        self.bullet_velocity = [-3, 0, 3]
        self.offset_x = [-15, 15]

        self.fleet_speed = 10
        self.fleet_drop_speed = 10
        self.alien_points = 50

    def increase_difficulty(self):
        """Increase movement and projectile speeds and reduce the enemy
        firing interval while maintaining its minimum cooldown.
        """

        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale

        self.enemy_bullet_speed *= self.difficulty_scale
        self.enemy_fire_interval = max(
            400, self.enemy_fire_interval / self.difficulty_scale
        )
