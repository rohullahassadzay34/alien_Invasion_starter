import pygame


class Enemy_bullet(pygame.sprite.Sprite):
    """Represent enemy projectiles and manage their downward movement."""

    def __init__(self, game, alien):
        """Initialize the projectile's appearance and position beneath the firing alien."""
        super().__init__()
        self.game = game
        self.settings = game.settings

        # self.image = pygame.Surface(
         #   (self.settings.enemy_bullet_w, self.settings.enemy_bullet_h)
        #)
        #self.image.fill((self.settings.enemy_bullet_color))

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.bullet_w, self.settings.bullet_h)
        )
        self.rect = self.image.get_rect()
        self.rect.midtop = alien.rect.midbottom
        self.rect_y = float(self.rect.y)

    def update(self):
        """Move the projectile downward and update its rectangle."""
        self.rect_y += self.settings.enemy_bullet_speed
        self.rect.y = int(self.rect_y)
