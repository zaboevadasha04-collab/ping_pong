import pygame

pygame.init()

font = pygame.font.Font(None, 50)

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
        self.speed = 2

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
        
class Ball:
    def __init__(self, x, y):
        self.image = pygame.image.load("ball.png")
        self.image = pygame.transform.scale(self.image, (30, 30))

        self.x = x
        self.y = y

        self.speed_x = 1
        self.speed_y = 1

    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y

        if self.y <= 0 or self.y >= HEIGHT - 30:
            self.speed_y = -self.speed_y
            
    def check_collision(self, paddle1, paddle2):
        ball_rect = pygame.Rect(self.x, self.y, 30, 30)

        paddle1_rect = pygame.Rect(
            paddle1.x,
            paddle1.y,
            paddle1.width,
            paddle1.height
        )

        paddle2_rect = pygame.Rect(
            paddle2.x,
            paddle2.y,
            paddle2.width,
            paddle2.height
        )

        if ball_rect.colliderect(paddle1_rect):
            self.speed_x = abs(self.speed_x)

        if ball_rect.colliderect(paddle2_rect):
            self.speed_x = -abs(self.speed_x)
            
    def check_game_over(self):
        if self.x <= 0:
            return "PLAYER 1 LOSE!"

        if self.x >= WIDTH - 30:
            return "PLAYER 2 LOSE!"

        return None

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

# Создаём две платформы
player1 = Paddle(30, HEIGHT // 2 - 50)
player2 = Paddle(WIDTH - 50, HEIGHT // 2 - 50)

ball = Ball(WIDTH // 2 - 15, HEIGHT // 2 - 15)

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
        
    
    ball.move()
    
    ball.check_collision(player1, player2)
    
    winner_text = ball.check_game_over()
    
    screen.fill((0, 180, 220))
    
    if winner_text:
        text = font.render(winner_text, True, (0, 0, 0))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False
        continue
    
    # Рисуем платформы
    player1.draw()
    player2.draw()
    
    ball.draw()

    pygame.display.flip()

pygame.quit()