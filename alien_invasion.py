"""
Program Name: Alien Invasion
Author: Rohullah Assadzay
Purpose: Manage the main game loop, game objects,
         player input, and overall gameplay.
"""
import sys
import pygame
from settings import Settings   
from ship import Ship
from arsenal import Arsenal
from game_stats import GameStats
# from alien import Alien
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD

class AlienInvasion:
    """Manage game resources, objects, and overall gameplay."""
    def __init__(self):
        """Initialize Pygame and create the game's resources."""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()
        

        self.screen = pygame.display.set_mode((self.settings.screen_w,self.settings.screen_h))

        pygame.display.set_caption(f"{self.settings.name} - Track 1: Custom Game Mechanics")
        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg  = pygame.transform.scale(self.bg, (self.settings.screen_w, self.settings.screen_h))

        self.game_stats = GameStats(self)
        
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)


        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet = AlienFleet(self)
        self.HUD = HUD(self)
        #self.alien_fleet.create_fleet()


        self.play_button = Button(self, 'Play')
        self.game_active = False

 
    def run_game(self):
        """Run the main game loop and coordinate game updates."""
                
        while self.running:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.alien_fleet.update_fleet()
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)


    def _check_collisions(self):
        """Handle collisions, update scores, and advance levels."""
        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._check_game_status()
            return 
        if pygame.sprite.spritecollideany(self.ship, self.alien_fleet.arsenal.arsenal):
            self._check_game_status()
            return


        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()
            return 

        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)
            self.HUD.update_scores()           
             

        if self.alien_fleet.check_destroyed_status():
            self._reset_level()
            self.settings.increase_difficulty()
            self.game_stats.update_level()
            self.HUD.update_level()



    def _check_game_status(self):
        """Handle ship loss and determine whether gameplay should end."""
        self.game_stats.ships_left -= 1
        if self.game_stats.ships_left > 0:            
            self._reset_level()
            self.ship._center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            self.play_button.update_message("Play Again")


        print(self.game_stats.ships_left)



    def _reset_level(self):
        """Remove existing bullets and recreate the alien fleet."""
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()
        self.alien_fleet.arsenal.arsenal.empty()
        self.alien_fleet.arsenal.last_enemy_fire_time = pygame.time.get_ticks()

    def restart_game(self):
        """Reset game settings and statistics and start a new game."""
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.HUD.update_scores()
        self.HUD.update_level()
        
        self._reset_level()
        self.ship._center_ship()
        self.ship.arsenal.current_firing_mode = 1
        self.HUD.update_weapon_mode()

        self.ship.moving_right = False
        self.ship.moving_left = False
        self.ship.moving_up = False
        self.ship.moving_down = False
        self.alien_fleet.fleet_direction = self.settings.fleet_direction

        self.game_active = True
        pygame.mouse.set_visible(False)

    def _update_screen(self):
        """Draw game objects and interface elements and refresh the display."""
        self.screen.blit(self.bg, (0,0))
        
        if self.game_active:
            self.ship.draw()
            self.alien_fleet.draw()
            self.ship.arsenal.draw()
            self.HUD.draw()
        else:
            self.HUD.draw_inactive_screen()
            self.play_button.draw()
            pygame.mouse.set_visible(True)

        pygame.display.flip()

    def _check_events(self):
        """Process keyboard and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False                   
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if self.game_active or event.key == pygame.K_q:
                    self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked ()

    def _check_button_clicked(self):
        """Check whether the Play button was clicked and restart the game."""
        mouse_pos = pygame.mouse.get_pos()
        if not self.game_active and self.play_button.check_cliked(mouse_pos):
            self.restart_game()

    def _check_keyup_events(self, event):
        """Stop the corresponding ship movement when a key is released."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False
        elif event.key == pygame.K_UP:
            self.ship.moving_up = False

    def _check_keydown_events(self, event):
            """Respond to key presses for movement, shooting, and quitting."""
            if event.key == pygame.K_RIGHT:
                self.ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                self.ship.moving_left = True
            elif event.key == pygame.K_UP:
                self.ship.moving_up = True
            elif event.key == pygame.K_DOWN:
                self.ship.moving_down = True
            elif event.key == pygame.K_1:
                self.ship.arsenal.current_firing_mode = 1
                self.HUD.update_weapon_mode()
            elif event.key == pygame.K_2:
                self.ship.arsenal.current_firing_mode = 2
                self.HUD.update_weapon_mode()
            elif event.key == pygame.K_3:
                self.ship.arsenal.current_firing_mode = 3
                self.HUD.update_weapon_mode()                
            elif event.key == pygame.K_SPACE:
                if self.ship.fire():
                    self.laser_sound.play()
                    self.laser_sound.fadeout(250)
                #play the laser sound
            elif event.key == pygame.K_q:
                self.running = False                   
                pygame.quit()
                sys.exit()

        

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
