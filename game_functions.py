import random
import sys
import pygame
from bullet import Bullet
from alien import Alien

def check_events(ai_game):
    """Respond to keyboard and mouse events."""

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                ai_game.ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                ai_game.ship.moving_left = True
            elif event.key == pygame.K_SPACE:
                fire_bullet(ai_game)

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                ai_game.ship.moving_right = False
            elif event.key == pygame.K_LEFT:
                ai_game.ship.moving_left = False


def fire_bullet(ai_game):
    """Create a new bullet."""

    if len(ai_game.bullets) < ai_game.settings.bullets_allowed:
        new_bullet = Bullet(ai_game)
        ai_game.bullets.add(new_bullet)



def update_bullets(ai_game):
    """Update bullets and detect collisions."""

    ai_game.bullets.update()

    
    for bullet in ai_game.bullets.copy():
        if bullet.rect.bottom <= 0:
            ai_game.bullets.remove(bullet)

    
    collisions = pygame.sprite.groupcollide(
    ai_game.bullets,
    ai_game.aliens,
    True,
    True
)

    for aliens_hit in collisions.values():
        ai_game.score += len(aliens_hit) * ai_game.settings.alien_points

    
    if not ai_game.aliens:
        create_fleet(ai_game)



def update_screen(ai_game):
    """Update images on the screen."""

    ai_game.screen.fill(ai_game.settings.bg_color)

    for alien in ai_game.aliens.sprites():
        ai_game.screen.blit(alien.image, alien.rect)

    for bullet in ai_game.bullets.sprites():
        bullet.draw_bullet()

    ai_game.ship.blitme()


    score_image = ai_game.score_font.render(
    f"Score: {ai_game.score}",
    True,
    (255, 255, 255)
)
    score_rect = score_image.get_rect()
    score_rect.topright = (ai_game.settings.screen_width - 20, 20)

    ai_game.screen.blit(score_image, score_rect)
    pygame.display.flip()




def create_fleet(ai_game):
    """Create aliens at random positions."""

    alien_width = 50
    alien_height = 40
    created_aliens = []

    while len(created_aliens) < 15:
        alien = Alien(ai_game)

        x = random.randint(0, ai_game.settings.screen_width - alien_width)
        y = random.randint(30, ai_game.settings.screen_height // 2)

        alien.rect.x = x
        alien.rect.y = y
        alien.x = float(x)

        # Prevent aliens from overlapping.
        if not any(alien.rect.inflate(15, 15).colliderect(a.rect)
                   for a in created_aliens):
            created_aliens.append(alien)
            ai_game.aliens.add(alien)



def update_aliens(ai_game):
    """Move the alien fleet."""

    for alien in ai_game.aliens.sprites():
        alien.x += ai_game.settings.alien_speed * ai_game.settings.fleet_direction
        alien.rect.x = alien.x

    check_fleet_edges(ai_game)


def check_fleet_edges(ai_game):
    """Change fleet direction at screen edges."""

    for alien in ai_game.aliens.sprites():
        if alien.check_edges():
            for fleet_alien in ai_game.aliens.sprites():
                fleet_alien.rect.y += ai_game.settings.fleet_drop_speed

            ai_game.settings.fleet_direction *= -1
            break
