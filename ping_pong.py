import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping-Pong")

# Класс платформы
class Paddle:
    def __init__(self, x, y):
        self.width = 20
        self.height = 100
        self.x = x
        self.y = y
        self.speed = 1

    def draw(self):
        pygame.draw.rect(
            screen,
            (255, 255, 255),
            (self.x, self.y, self.width, self.height)
        )
        pygame.draw.rect(
            screen,
            (0, 0, 0),
            (self.x, self.y, self.width, self.height),
            2
        )

# Создаём две платформы
player1 = Paddle(30, HEIGHT // 2 - 50)
player2 = Paddle(WIDTH - 50, HEIGHT // 2 - 50)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Управление платформами
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] and player1.y > 0:
        player1.y -= player1.speed

    if keys[pygame.K_s] and player1.y < HEIGHT - player1.height:
        player1.y += player1.speed

    if keys[pygame.K_UP] and player2.y > 0:
        player2.y -= player2.speed

    if keys[pygame.K_DOWN] and player2.y < HEIGHT - player2.height:
        player2.y += player2.speed

    screen.fill((0, 180, 220))

    # Рисуем платформы
    player1.draw()
    player2.draw()

    pygame.display.flip()

pygame.quit()