import pygame
import random
from enemy_bullet import Enemy_bullet


class Enemy_Arsenal:
    """Manage enemy projectiles, randomized firing, firing cooldowns, and projectile limits."""

    def __init__(self, game):
        """Initialize the enemy arsenal, sprite group, and firing cooldown."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.arsenal = pygame.sprite.Group()

        self.last_enemy_fire_time = 0

    def fire_bullet(self, alien_group):
        """Randomly select an alien and fire a projectile when the cooldown and projectile limit allow."""
        if alien_group:
            self.current_time = pygame.time.get_ticks()
            elapsed_time = self.current_time - self.last_enemy_fire_time
            if len(self.arsenal) < self.settings.enemy_bullet_amount:
                if elapsed_time >= self.settings.enemy_fire_interval:
                    firing_alien = random.choice(alien_group.sprites())
                    enemy_bullet = Enemy_bullet(self.game, firing_alien)
                    self.arsenal.add(enemy_bullet)
                    self.last_enemy_fire_time = self.current_time

    def update_arsenal(self):
        """Update enemy projectiles and remove those that leave the screen."""
        self.arsenal.update()
        for enemy_bullet in self.arsenal.copy():
            if enemy_bullet.rect.top >= self.settings.screen_h:
                enemy_bullet.remove(self.arsenal)

    def draw(self):
        """Draw all active enemy projectiles on the screen."""
        self.arsenal.draw(self.screen)
