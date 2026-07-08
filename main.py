import pygame

pygame.init()

info = pygame.display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF)
pygame.display.set_caption("Ping Pong Final")
clock = pygame.time.Clock()

BALL_SIZE = int(SCREEN_HEIGHT * 0.04)
PADDLE_WIDTH = int(SCREEN_WIDTH * 0.06)
PADDLE_HEIGHT = int(SCREEN_HEIGHT * 0.16)

try:
    raw_ball_img = pygame.image.load("assets/ball.png").convert_alpha()
    raw_paddle_img = pygame.image.load("assets/paddle.png").convert_alpha()
    
    ball_img = pygame.transform.scale(raw_ball_img, (BALL_SIZE, BALL_SIZE))
    
    paddle_img = pygame.transform.scale(raw_paddle_img, (PADDLE_WIDTH, PADDLE_HEIGHT))
    
    paddle_img_blue = pygame.Surface((PADDLE_WIDTH, PADDLE_HEIGHT), pygame.SRCALPHA)
    mask = pygame.mask.from_surface(paddle_img)
    for x in range(PADDLE_WIDTH):
        for y in range(PADDLE_HEIGHT):
            if mask.get_at((x, y)):
                paddle_img_blue.set_at((x, y), (50, 120, 255, 255))
                
except pygame.error:
    ball_img = pygame.Surface((BALL_SIZE, BALL_SIZE))
    ball_img.fill((255, 255, 255))
    paddle_img = pygame.Surface((PADDLE_WIDTH, PADDLE_HEIGHT))
    paddle_img.fill((255, 50, 50))
    paddle_img_blue = pygame.Surface((PADDLE_WIDTH, PADDLE_HEIGHT))
    paddle_img_blue.fill((50, 120, 255))

ball = ball_img.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
paddle_l = paddle_img.get_rect(midleft=(int(SCREEN_WIDTH * 0.04), SCREEN_HEIGHT // 2))
paddle_r = paddle_img_blue.get_rect(midright=(SCREEN_WIDTH - int(SCREEN_WIDTH * 0.04), SCREEN_HEIGHT // 2))

PLAYER_SPEED = int(SCREEN_HEIGHT * 0.012)
BOT_SPEED = int(SCREEN_HEIGHT * 0.0065)
BALL_START_SPEED_X = int(SCREEN_WIDTH * 0.006)
BALL_START_SPEED_Y = int(SCREEN_HEIGHT * 0.008)

ball_speed_x = BALL_START_SPEED_X
ball_speed_y = BALL_START_SPEED_Y

score_player = 0
score_bot = 0
font_size = int(SCREEN_HEIGHT * 0.06)
font = pygame.font.SysFont("Arial", font_size)

game_mode = "menu"

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    ball_speed_x *= -1
    ball_speed_y = BALL_START_SPEED_Y

running = True
while running:
    
    if game_mode == "menu":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_1:
                    game_mode = "bot"
                    score_player, score_bot = 0, 0
                elif event.key == pygame.K_2:
                    game_mode = "2_players"
                    score_player, score_bot = 0, 0

        screen.fill((30, 30, 40))
        title_text = font.render("Выберите режим игры:", True, (255, 255, 255))
        mode1_text = font.render("Нажмите [1] — Игра против БОТА", True, (200, 200, 200))
        mode2_text = font.render("Нажмите [2] — Игра ВДВОЕМ (Стрелочки)", True, (200, 200, 200))
        exit_text = font.render("Нажмите [ESC] — Выход из игры", True, (150, 150, 150))

        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT * 0.3))
        screen.blit(mode1_text, (SCREEN_WIDTH // 2 - mode1_text.get_width() // 2, SCREEN_HEIGHT * 0.45))
        screen.blit(mode2_text, (SCREEN_WIDTH // 2 - mode2_text.get_width() // 2, SCREEN_HEIGHT * 0.55))
        screen.blit(exit_text, (SCREEN_WIDTH // 2 - exit_text.get_width() // 2, SCREEN_HEIGHT * 0.7))
        
        pygame.display.flip()
        clock.tick(60)
        continue

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                game_mode = "menu"

    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_w] and paddle_l.top > 0:
        paddle_l.y -= PLAYER_SPEED
    if keys[pygame.K_s] and paddle_l.bottom < SCREEN_HEIGHT:
        paddle_l.y += PLAYER_SPEED

    if game_mode == "2_players":
        if keys[pygame.K_UP] and paddle_r.top > 0:
            paddle_r.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] and paddle_r.bottom < SCREEN_HEIGHT:
            paddle_r.y += PLAYER_SPEED
    elif game_mode == "bot":
        if paddle_r.centery < ball.centery and paddle_r.bottom < SCREEN_HEIGHT:
            paddle_r.y += BOT_SPEED
        if paddle_r.centery > ball.centery and paddle_r.top > 0:
            paddle_r.y -= BOT_SPEED

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >= SCREEN_HEIGHT:
        ball_speed_y *= -1

    if ball.colliderect(paddle_l) and ball_speed_x < 0:
        ball_speed_x *= -1
    if ball.colliderect(paddle_r) and ball_speed_x > 0:
        ball_speed_x *= -1

    if ball.left <= 0:
        score_bot += 1
        reset_ball()
    if ball.right >= SCREEN_WIDTH:
        score_player += 1
        reset_ball()

    screen.fill((30, 30, 40))
    
    screen.blit(paddle_img, paddle_l)
    screen.blit(paddle_img_blue, paddle_r)
    screen.blit(ball_img, ball)

    right_label = "Игрок 2" if game_mode == "2_players" else "Бот"
    player_text = font.render(f"Игрок 1: {score_player}", True, (255, 100, 100))
    bot_text = font.render(f"{right_label}: {score_bot}", True, (100, 150, 255))
    
    screen.blit(player_text, (int(SCREEN_WIDTH * 0.05), int(SCREEN_HEIGHT * 0.03)))
    screen.blit(bot_text, (SCREEN_WIDTH - int(SCREEN_WIDTH * 0.25), int(SCREEN_HEIGHT * 0.03)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()