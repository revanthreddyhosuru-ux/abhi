import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Abhisball Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)

# Ball properties
ball_radius = 30
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 5
ball_speed_y = 4

# Font for displaying ball name
font = pygame.font.SysFont(None, 40)

clock = pygame.time.Clock()

def draw_ball(x, y):
    pygame.draw.circle(screen, BLUE, (x, y), ball_radius)
    label = font.render("abhisball", True, WHITE)
    label_rect = label.get_rect(center=(x, y))
    screen.blit(label, label_rect)

def main():
    global ball_x, ball_y, ball_speed_x, ball_speed_y
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Ball movement
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        # Bounce off walls
        if ball_x - ball_radius < 0 or ball_x + ball_radius > WIDTH:
            ball_speed_x *= -1
        if ball_y - ball_radius < 0 or ball_y + ball_radius > HEIGHT:
            ball_speed_y *= -1

        draw_ball(ball_x, ball_y)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()