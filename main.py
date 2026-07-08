from pygame import *

init()

info = display.Info()
SCREEN_WIDTH = info.current_w
SCREEN_HEIGHT = info.current_h

screen = display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), FULLSCREEN | HWSURFACE | DOUBLEBUF)
display.set_caption("Ping Pong Final")
clock = time.Clock()

BALL_SIZE = int(SCREEN_HEIGHT * 0.04)
PADDLE_WIDTH = int(SCREEN_WIDTH * 0.06)
PADDLE_HEIGHT = int(SCREEN_HEIGHT * 0.16)

try:
    raw_ball_img = image.load("assets/ball.png").convert_alpha()
    raw_paddle_img = image.load("assets/paddle.png").convert_alpha()
    
    ball_img = transform.scale(raw_ball_img, (BALL_SIZE, BALL_SIZE))
    paddle_img = transform.scale(raw_paddle_img, (PADDLE_WIDTH, PADDLE_HEIGHT))
    
    paddle_img_blue = Surface((PADDLE_WIDTH, PADDLE_HEIGHT), SRCALPHA)
    p_mask = mask.from_surface(paddle_img)
    for x in range(PADDLE_WIDTH):
        for y in range(PADDLE_HEIGHT):
            if p_mask.get_at((x, y)):
                paddle_img_blue.set_at((x, y), (50, 120, 255, 255))
                
except:
    ball_img = Surface((BALL_SIZE, BALL_SIZE))
    ball_img.fill((255, 255, 255))
    paddle_img = Surface((PADDLE_WIDTH, PADDLE_HEIGHT))
    paddle_img.fill((255, 50, 50))
    paddle_img_blue = Surface((PADDLE_WIDTH, PADDLE_HEIGHT))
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
game_font = font.SysFont("Arial", font_size)

game_mode = "menu"

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    ball_speed_x *= -1
    ball_speed_y = BALL_START_SPEED_Y

running = True
while running:
    
    if game_mode == "menu":
        for e in event.get():
            if e.type == QUIT:
                running = False
            elif e.type == KEYDOWN:
                if e.key == K_ESCAPE:
                    running = False
                elif e.key == K_1:
                    game_mode = "bot"
                    score_player, score_bot = 0, 0
                elif e.key == K_2:
                    game_mode = "2_players"
                    score_player, score_bot = 0, 0

        screen.fill((30, 30, 40))
        title_text = game_font.render("Выберите режим игры:", True, (255, 255, 255))
        mode1_text = game_font.render("Нажмите [1] — Игра против БОТА", True, (200, 200, 200))
        mode2_text = game_font.render("Нажмите [2] — Игра ВДВОЕМ (Стрелочки)", True, (200, 200, 200))
        exit_text = game_font.render("Нажмите [ESC] — Выход из игры", True, (150, 150, 150))

        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT * 0.3))
        screen.blit(mode1_text, (SCREEN_WIDTH // 2 - mode1_text.get_width() // 2, SCREEN_HEIGHT * 0.45))
        screen.blit(mode2_text, (SCREEN_WIDTH // 2 - mode2_text.get_width() // 2, SCREEN_HEIGHT * 0.55))
        screen.blit(exit_text, (SCREEN_WIDTH // 2 - exit_text.get_width() // 2, SCREEN_HEIGHT * 0.7))
        
        display.flip()
        clock.tick(60)
        continue

    if game_mode == "game_over":
        for e in event.get():
            if e.type == QUIT:
                running = False
            elif e.type == KEYDOWN:
                if e.key in [K_ESCAPE, K_SPACE, K_RETURN]:
                    game_mode = "menu"

        screen.fill((20, 20, 30))
        right_label = "Игрок 2" if score_bot >= 5 and score_player < 5 else "Бот"
        
        if score_player >= 5:
            win_msg = "Победа Игрока 1!"
            win_color = (100, 255, 100)
        else:
            win_msg = f"Победил {right_label}! Вы проиграли."
            win_color = (255, 100, 100)
            
        t1 = game_font.render(win_msg, True, win_color)
        t2 = game_font.render(f"Финальный счет: {score_player} - {score_bot}", True, (200, 200, 200))
        t3 = game_font.render("Нажмите [ПРОБЕЛ] или [ESC] для выхода в меню", True, (150, 150, 150))
        
        screen.blit(t1, (SCREEN_WIDTH // 2 - t1.get_width() // 2, SCREEN_HEIGHT * 0.35))
        screen.blit(t2, (SCREEN_WIDTH // 2 - t2.get_width() // 2, SCREEN_HEIGHT * 0.48))
        screen.blit(t3, (SCREEN_WIDTH // 2 - t3.get_width() // 2, SCREEN_HEIGHT * 0.65))
        
        display.flip()
        clock.tick(60)
        continue

    for e in event.get():
        if e.type == QUIT:
            running = False
        elif e.type == KEYDOWN:
            if e.key == K_ESCAPE:
                game_mode = "menu"

    keys = key.get_pressed()
    
    if keys[K_w] and paddle_l.top > 0:
        paddle_l.y -= PLAYER_SPEED
    if keys[K_s] and paddle_l.bottom < SCREEN_HEIGHT:
        paddle_l.y += PLAYER_SPEED

    if game_mode == "2_players":
        if keys[K_UP] and paddle_r.top > 0:
            paddle_r.y -= PLAYER_SPEED
        if keys[K_DOWN] and paddle_r.bottom < SCREEN_HEIGHT:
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

    if score_player >= 5 or score_bot >= 5:
        game_mode = "game_over"

    screen.fill((30, 30, 40))
    
    screen.blit(ball_img, ball)
    screen.blit(paddle_img, paddle_l)
    screen.blit(paddle_img_blue, paddle_r)

    right_label = "Игрок 2" if game_mode == "2_players" else "Бот"
    player_text = game_font.render(f"Игрок 1: {score_player}", True, (255, 100, 100))
    bot_text = game_font.render(f"{right_label}: {score_bot}", True, (100, 150, 255))
    
    screen.blit(player_text, (int(SCREEN_WIDTH * 0.05), int(SCREEN_HEIGHT * 0.03)))
    screen.blit(bot_text, (SCREEN_WIDTH - int(SCREEN_WIDTH * 0.25), int(SCREEN_HEIGHT * 0.03)))

    display.flip()
    clock.tick(60)

quit()
