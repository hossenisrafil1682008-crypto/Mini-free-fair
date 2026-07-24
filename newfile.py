import pygame
import math
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Free Fire V4")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Colors
WHITE = (255, 255, 255)
GREEN = (40, 180, 40)
RED = (255, 0, 0)
BLUE = (0, 120, 255)
GRAY = (180, 180, 180)
BLACK = (0, 0, 0)

# Player
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_radius = 20
player_speed = 5
player_hp = 100

# Enemy
enemy_x = random.randint(50, WIDTH - 50)
enemy_y = random.randint(50, HEIGHT - 50)
enemy_radius = 20
enemy_speed = 2

score = 0
# Bullet
bullets = []
bullet_speed = 10

# Joystick
joystick_center = (100, 500)
joystick_radius = 60
stick_radius = 25
stick_x, stick_y = joystick_center
drag = False

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Fire Bullet
            bullets.append([player_x, player_y, enemy_x, enemy_y])

            if math.hypot(mx - joystick_center[0], my - joystick_center[1]) <= joystick_radius:
                drag = True

        elif event.type == pygame.MOUSEBUTTONUP:
            drag = False
            stick_x, stick_y = joystick_center

        elif event.type == pygame.MOUSEMOTION and drag:
            mx, my = event.pos

            dx = mx - joystick_center[0]
            dy = my - joystick_center[1]

            dist = math.hypot(dx, dy)

            if dist > joystick_radius:
                dx = dx / dist * joystick_radius
                dy = dy / dist * joystick_radius

            stick_x = joystick_center[0] + dx
            stick_y = joystick_center[1] + dy

            player_x += dx / joystick_radius * player_speed
            player_y += dy / joystick_radius * player_speed

            # Screen Bound
            player_x = max(player_radius, min(WIDTH - player_radius, player_x))
            player_y = max(player_radius, min(HEIGHT - player_radius, player_y))
                # Enemy Follow Player
    dx = player_x - enemy_x
    dy = player_y - enemy_y
    dist = math.hypot(dx, dy)

    if dist != 0:
        enemy_x += dx / dist * enemy_speed
        enemy_y += dy / dist * enemy_speed

    # Enemy Hit Player
    if math.hypot(player_x - enemy_x, player_y - enemy_y) < player_radius + enemy_radius:
        player_hp -= 1

    # Move Bullets
    for bullet in bullets[:]:
        bx, by, tx, ty = bullet

        bdx = tx - bx
        bdy = ty - by
        bdist = math.hypot(bdx, bdy)

        if bdist != 0:
            bx += bdx / bdist * bullet_speed
            by += bdy / bdist * bullet_speed

        bullet[0] = bx
        bullet[1] = by

        # Bullet Hit Enemy
        if math.hypot(bx - enemy_x, by - enemy_y) < enemy_radius:
            score += 1
            enemy_x = random.randint(50, WIDTH - 50)
            enemy_y = random.randint(50, HEIGHT - 50)
            bullets.remove(bullet)

        # Remove Bullet
        elif bx < 0 or bx > WIDTH or by < 0 or by > HEIGHT:
            bullets.remove(bullet)
                # Draw
    screen.fill((50, 180, 50))

    # Joystick
    pygame.draw.circle(screen, GRAY, joystick_center, joystick_radius, 4)
    pygame.draw.circle(screen, BLUE, (int(stick_x), int(stick_y)), stick_radius)

    # Bullets
    for bullet in bullets:
        pygame.draw.circle(screen, BLACK, (int(bullet[0]), int(bullet[1])), 5)

    # Player
    pygame.draw.circle(screen, BLUE, (int(player_x), int(player_y)), player_radius)

    # Enemy
    pygame.draw.circle(screen, RED, (int(enemy_x), int(enemy_y)), enemy_radius)

    # HP Bar
    pygame.draw.rect(screen, RED, (20, 20, 100, 15))
    pygame.draw.rect(screen, GREEN, (20, 20, max(0, player_hp), 15))

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (20, 45))

    # Game Over
    if player_hp <= 0:
        over = font.render("GAME OVER", True, RED)
        screen.blit(over, (WIDTH // 2 - 70, HEIGHT // 2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False

    pygame.display.flip()

pygame.quit()