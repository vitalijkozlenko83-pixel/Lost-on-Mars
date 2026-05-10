import pygame
import math
import random
import os

# шлях до файлів
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# підгонка фону
def load_cover_image(path, screen_width, screen_height):
    image = pygame.image.load(path).convert()
    img_w, img_h = image.get_size()

    scale = max(screen_width / img_w, screen_height / img_h)

    new_w = int(img_w * scale)
    new_h = int(img_h * scale)

    image = pygame.transform.smoothscale(image, (new_w, new_h))

    x = (screen_width - new_w) // 2
    y = (screen_height - new_h) // 2

    return image, x, y


# запуск гри
def run_game():
    pygame.init()

    # розмір вікна
    WIDTH = 1600
    HEIGHT = 800

    # екран
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Lost on Mars")

    # іконка
    icon = pygame.image.load(os.path.join(BASE_DIR, "mars.ico"))
    pygame.display.set_icon(icon)

    # fps
    clock = pygame.time.Clock()

    # шрифти
    font = pygame.font.SysFont("consolas", 30)
    small_font = pygame.font.SysFont("consolas", 22)
    big_font = pygame.font.SysFont("consolas", 42)

    # кольори
    WHITE = (255, 255, 255)
    RED = (220, 70, 70)
    GREEN = (80, 255, 120)
    ORANGE = (230, 120, 40)
    BLACK = (0, 0, 0)

    # вступ
    intro_bg = pygame.image.load(os.path.join(BASE_DIR, "intro.png")).convert()
    intro_bg = pygame.transform.smoothscale(intro_bg, (WIDTH, HEIGHT))

    # фон гри
    background, bg_x, bg_y = load_cover_image(
        os.path.join(BASE_DIR, "marsground.png"),
        WIDTH,
        HEIGHT
    )

    # база
    base_img = pygame.image.load(os.path.join(BASE_DIR, "base.png")).convert_alpha()
    base_img = pygame.transform.smoothscale(base_img, (180, 120))

    # текст вступу
    intro_text = """СИСТЕМА АКТИВОВАНА...

Зв’язок із Землею втрачено.
Ніхто не відповідає.

Ти на Марсі.

Корабель пошкоджений.
Системи повільно відключаються.

Повітря обмежене.
Час не на твоєму боці.

Десь тут є база.
Єдиний шанс вижити.

Знайди її.

Або залишся тут назавжди.
"""

    # змінні вступу
    intro_done = False
    intro_index = 0
    intro_timer = 0
    intro_speed = 3

    # гравець
    class Player:
        def __init__(self):
            self.x = WIDTH // 2
            self.y = HEIGHT // 2
            self.speed = 4
            self.radius = 14
            self.energy = 60

        # рух
        def move(self, keys, storm_active):
            moving = False
            speed = self.speed

            if storm_active:
                speed = 3

            if keys[pygame.K_w]:
                self.y -= speed
                moving = True

            if keys[pygame.K_s]:
                self.y += speed
                moving = True

            if keys[pygame.K_a]:
                self.x -= speed
                moving = True

            if keys[pygame.K_d]:
                self.x += speed
                moving = True

            # втрата енергії
            if moving:
                self.energy -= 0.28

            self.energy = max(0, self.energy)

            # межі карти
            self.x = max(0, min(WIDTH, self.x))
            self.y = max(0, min(HEIGHT, self.y))

        # малювання
        def draw(self):
            pygame.draw.circle(screen, (230, 230, 230), (int(self.x), int(self.y)), self.radius)
            pygame.draw.circle(screen, (80, 120, 160), (int(self.x), int(self.y) - 2), 6)
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius, 2)

    # справжня база
    class Base:
        def __init__(self):
            self.x = random.randint(140, WIDTH - 140)
            self.y = random.randint(140, HEIGHT - 140)

        def draw(self):
            screen.blit(base_img, (self.x - 90, self.y - 60))

    # фейкові бази
    class FakeBase:
        def __init__(self):
            self.x = random.randint(140, WIDTH - 140)
            self.y = random.randint(140, HEIGHT - 140)
            self.used = False

        def draw(self):
            screen.blit(base_img, (self.x - 90, self.y - 60))

            # затемнення
            if self.used:
                dark = pygame.Surface((180, 120), pygame.SRCALPHA)
                dark.fill((0, 0, 0, 110))
                screen.blit(dark, (self.x - 90, self.y - 60))

    # компас
    class Compass:
        def draw(self, player, base, storm_active, compass_broken):
            dx = base.x - player.x
            dy = base.y - player.y

            angle = math.atan2(dy, dx)

            # поломка
            if compass_broken:
                if random.randint(1, 100) <= 55:
                    angle += random.uniform(-2.4, 2.4)

            # шторм
            if storm_active:
                angle += random.uniform(-3.0, 3.0)

            cx = WIDTH - 95
            cy = 100
            length = 50

            ex = cx + math.cos(angle) * length
            ey = cy + math.sin(angle) * length

            pygame.draw.circle(screen, WHITE, (cx, cy), 60, 2)
            pygame.draw.line(screen, RED, (cx, cy), (ex, ey), 5)
            pygame.draw.circle(screen, WHITE, (cx, cy), 4)

    # шторм
    class Storm:
        def __init__(self):
            self.active = False
            self.timer = 0

        # запуск
        def update(self):
            if not self.active and random.randint(1, 250) == 1:
                self.active = True
                self.timer = 300

            if self.active:
                self.timer -= 1

                if self.timer <= 0:
                    self.active = False

        # малювання
        def draw(self):
            if self.active:
                overlay = pygame.Surface((WIDTH, HEIGHT))
                overlay.set_alpha(125)
                overlay.fill((190, 95, 35))
                screen.blit(overlay, (0, 0))

    # туман
    class Fog:
        def draw(self, player):
            fog = pygame.Surface((WIDTH, HEIGHT))
            fog.fill(BLACK)

            pygame.draw.circle(
                fog,
                (255, 255, 255),
                (int(player.x), int(player.y)),
                105
            )

            fog.set_colorkey((255, 255, 255))
            fog.set_alpha(215)

            screen.blit(fog, (0, 0))

    # створення об'єктів
    player = Player()
    base = Base()
    fake_bases = [FakeBase(), FakeBase(), FakeBase()]
    compass = Compass()
    storm = Storm()
    fog = Fog()

    # змінні гри
    running = True
    win = False
    lose = False
    message = ""
    message_timer = 0
    compass_broken = False

    # цикл гри
    while running:
        clock.tick(60)

        # події
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # пропуск вступу
            if not intro_done and event.type == pygame.KEYDOWN:
                if intro_index < len(intro_text):
                    intro_index = len(intro_text)
                else:
                    intro_done = True

            # рестарт
            if (win or lose) and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    run_game()
                    return

        # вступ
        if not intro_done:
            screen.blit(intro_bg, (0, 0))

            dark = pygame.Surface((WIDTH, HEIGHT))
            dark.set_alpha(170)
            dark.fill(BLACK)
            screen.blit(dark, (0, 0))

            intro_timer += 1

            if intro_timer >= intro_speed:
                intro_index += 1
                intro_timer = 0

            intro_index = min(intro_index, len(intro_text))
            shown_text = intro_text[:intro_index]

            y = HEIGHT // 10

            for line in shown_text.split("\n"):
                text_surface = font.render(line, True, WHITE)
                text_rect = text_surface.get_rect(center=(WIDTH // 2, y))
                screen.blit(text_surface, text_rect)
                y += 35

            hint = small_font.render("Натисни будь-яку клавішу", True, RED)
            hint_rect = hint.get_rect(center=(WIDTH // 2, HEIGHT - 35))
            screen.blit(hint, hint_rect)

            pygame.display.flip()
            continue

        # логіка гри
        if not win and not lose:
            keys = pygame.key.get_pressed()

            player.move(keys, storm.active)
            storm.update()

            # буря
            if storm.active:
                compass_broken = True
                player.energy -= 0.09
                player.energy = max(0, player.energy)

            # фейкові бази
            for fake_base in fake_bases:
                fake_distance = math.hypot(fake_base.x - player.x, fake_base.y - player.y)

                if fake_distance < 60 and not fake_base.used:
                    fake_base.used = True
                    player.energy -= 12
                    player.energy = max(0, player.energy)
                    message = "! ВТРАТА ЕНЕРГІЇ"
                    message_timer = 180

            if message_timer > 0:
                message_timer -= 1
            else:
                message = ""

            # перевірка перемоги
            distance = math.hypot(base.x - player.x, base.y - player.y)

            if distance < 60:
                win = True

            # перевірка програшу
            if player.energy <= 0:
                lose = True

        # малювання фону
        screen.blit(background, (bg_x, bg_y))

        # затемнення
        game_dark = pygame.Surface((WIDTH, HEIGHT))
        game_dark.set_alpha(35)
        game_dark.fill(BLACK)
        screen.blit(game_dark, (0, 0))

        # малювання баз
        for fake_base in fake_bases:
            fake_base.draw()

        base.draw()
        player.draw()

        # ефекти
        storm.draw()
        fog.draw(player)
        compass.draw(player, base, storm.active, compass_broken)

        # панель
        hud = pygame.Surface((360, 140))
        hud.set_alpha(175)
        hud.fill(BLACK)
        screen.blit(hud, (15, 15))

        # енергія
        energy_label = small_font.render("ЕНЕРГІЯ", True, WHITE)
        screen.blit(energy_label, (30, 25))

        pygame.draw.rect(screen, (60, 60, 60), (30, 60, 220, 24))

        energy_width = int((player.energy / 60) * 220)
        energy_width = max(0, min(220, energy_width))

        if player.energy > 30:
            energy_color = GREEN
        elif player.energy > 15:
            energy_color = ORANGE
        else:
            energy_color = RED

        pygame.draw.rect(screen, energy_color, (30, 60, energy_width, 24))
        pygame.draw.rect(screen, WHITE, (30, 60, 220, 24), 2)

        # статус
        status_text = "БУРЯ" if storm.active else "НОРМА"
        status_color = RED if storm.active else GREEN
        status = small_font.render(f"СТАТУС: {status_text}", True, status_color)
        screen.blit(status, (30, 95))

        # повідомлення
        if message != "":
            msg = small_font.render(message, True, RED)
            screen.blit(msg, (30, 120))

        # ціль
        obj_panel = pygame.Surface((500, 55))
        obj_panel.set_alpha(175)
        obj_panel.fill(BLACK)
        screen.blit(obj_panel, (WIDTH // 2 - 250, HEIGHT - 85))

        objective = small_font.render("ЦІЛЬ: ЗНАЙТИ СПРАВЖНЮ БАЗУ", True, WHITE)
        objective_rect = objective.get_rect(center=(WIDTH // 2, HEIGHT - 58))
        screen.blit(objective, objective_rect)

        # перемога
        if win:
            text1 = big_font.render("БАЗУ ЗНАЙДЕНО!", True, WHITE)
            text2 = small_font.render("ПРОБІЛ - ПЕРЕЗАПУСК", True, GREEN)

            screen.blit(text1, text1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
            screen.blit(text2, text2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 35)))

        # програш
        if lose:
            text1 = big_font.render("ЕНЕРГІЯ ЗАКІНЧИЛАСЯ", True, RED)
            text2 = small_font.render("ПРОБІЛ - ПЕРЕЗАПУСК", True, WHITE)

            screen.blit(text1, text1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
            screen.blit(text2, text2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 35)))

        pygame.display.flip()

    pygame.quit()