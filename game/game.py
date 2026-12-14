"""Главный класс игры: игровой цикл, интерфейс и правила."""

import pygame
from game.settings import (
    WIDTH, HEIGHT, FPS, BACKGROUND, WHITE, YELLOW, RED, BLUE, CYAN
)
from game.player import Player
from game.level import Level
from game.storage import save_result


class Game:
    """Управляет всей игровой сессией."""

    def __init__(self, player_name, difficulty, speed, lives):
        self.fullscreen = False
        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT), pygame.SCALED
        )
        pygame.display.set_caption("SPACE HOP — Космический прыжок")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 32)
        self.big_font = pygame.font.Font(None, 58)

        self.player_name = player_name
        self.difficulty = difficulty
        self.speed_multiplier = speed
        self.start_lives = lives
        self.lives = lives
        self.level_number = 1
        self.score = 0
        self.state = "menu"
        self.saved = False
        self.camera_y = 0
        self.stars = [(i * 97 % WIDTH, i * 53 % HEIGHT) for i in range(45)]
        self.start_level()
    def toggle_fullscreen(self):
        self.fullscreen = not self.fullscreen

        if self.fullscreen:
            self.screen = pygame.display.set_mode(
                (WIDTH, HEIGHT),
                pygame.FULLSCREEN | pygame.SCALED
            )
        else:
            self.screen = pygame.display.set_mode(
                (WIDTH, HEIGHT),
                pygame.SCALED
            )
    def start_level(self):
        self.level = Level(self.level_number, self.difficulty)
        self.player = Player(WIDTH // 2 - 18, HEIGHT - 135)
        self.camera_y = 0

    def draw_text(self, text, x, y, color=WHITE, font=None, center=False):
        font = font or self.font
        image = font.render(str(text), True, color)
        rect = image.get_rect()
        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        self.screen.blit(image, rect)

    def draw_background(self):
        self.screen.fill(BACKGROUND)
        for x, y in self.stars:
            pygame.draw.circle(self.screen, (170, 190, 230), (x, y), 2)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.state = "quit"

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11:
                    self.toggle_fullscreen()

                elif event.key == pygame.K_ESCAPE and self.fullscreen:
                    self.toggle_fullscreen()

                elif self.state == "menu" and event.key in (
                    pygame.K_RETURN, pygame.K_SPACE
                ):
                    self.state = "playing"

                elif self.state in ("game_over", "win") and event.key == pygame.K_RETURN:
                    self.state = "menu"
                    self.reset_game()

    def reset_game(self):
        self.lives = self.start_lives
        self.level_number = 1
        self.score = 0
        self.saved = False
        self.start_level()

    def update_game(self, dt):
        keys = pygame.key.get_pressed()
        self.player.move(keys, dt * self.speed_multiplier)
        self.level.update(dt * self.speed_multiplier)

        # Камера поднимается вслед за игроком.
        if self.player.rect.y - self.camera_y < 240:
            self.camera_y = self.player.rect.y - 240

        # Проверяем приземление на платформы.
        if self.player.velocity_y > 0:
            for platform in self.level.platforms:
                if (self.player.rect.colliderect(platform.rect)
                        and self.player.rect.bottom - self.player.velocity_y * dt <= platform.rect.top + 8):
                    self.player.rect.bottom = platform.rect.top
                    self.player.bounce(platform.kind == "spring")
                    if platform.kind == "fragile":
                        self.level.platforms.remove(platform)
                    break

        # Сбор кристаллов.
        for crystal in self.level.crystals[:]:
            if self.player.rect.colliderect(crystal):
                self.level.crystals.remove(crystal)
                self.score += 10

        # Столкновение с метеоритами.
        for meteor in self.level.meteors:
            if self.player.rect.colliderect(meteor):
                self.lose_life()
                return

        # Игрок упал ниже экрана.
        if self.player.rect.top - self.camera_y > HEIGHT:
            self.lose_life()
            return

        # Проверка портала и переход на следующий уровень.
        if self.player.rect.y < self.level.goal_y + 35:
            self.level_number += 1
            if self.level_number > 10:
                self.state = "win"
                self.save_session(True)
            else:
                self.start_level()

    def lose_life(self):
        self.lives -= 1
        if self.lives <= 0:
            self.state = "game_over"
            self.save_session(False)
        else:
            self.start_level()

    def save_session(self, won):
        if not self.saved:
            save_result(self.player_name, self.difficulty, self.score,
                        min(self.level_number, 10), won, self.lives)
            self.saved = True

    def draw_hud(self):
        self.draw_text(f"Игрок: {self.player_name}", 15, 12)
        self.draw_text(f"Уровень: {self.level_number}/10", 15, 42, CYAN)
        self.draw_text(f"Очки: {self.score}", 620, 12, YELLOW)
        self.draw_text(f"Жизни: {self.lives}", 620, 42, RED)

    def draw_menu(self):
        self.draw_background()
        self.draw_text("SPACE HOP", WIDTH // 2, 170, CYAN, self.big_font, True)
        self.draw_text("Космический прыжок", WIDTH // 2, 225, WHITE, self.font, True)
        self.draw_text(f"Игрок: {self.player_name}", WIDTH // 2, 300, YELLOW, center=True)
        self.draw_text(f"Сложность: {self.difficulty}", WIDTH // 2, 340, WHITE, center=True)
        self.draw_text("Нажмите ENTER или SPACE, чтобы начать", WIDTH // 2, 430,
                       CYAN, center=True)
        self.draw_text("Управление: стрелки или A / D", WIDTH // 2, 475,
                       WHITE, center=True)
        self.draw_text("F11 - Полноэкранный режим", 20, 560, CYAN)

    def draw_end_screen(self, won):
        self.draw_background()
        title = "ПОБЕДА!" if won else "ИГРА ОКОНЧЕНА"
        color = CYAN if won else RED
        self.draw_text(title, WIDTH // 2, 190, color, self.big_font, True)
        self.draw_text(f"Игрок: {self.player_name}", WIDTH // 2, 275, WHITE, center=True)
        self.draw_text(f"Очки: {self.score}", WIDTH // 2, 320, YELLOW, center=True)
        self.draw_text(f"Достигнутый уровень: {min(self.level_number, 10)}",
                       WIDTH // 2, 360, WHITE, center=True)
        self.draw_text("ENTER — вернуться в меню", WIDTH // 2, 445, CYAN, center=True)

    def draw_game(self):
        self.draw_background()
        self.level.draw(self.screen, self.camera_y)
        self.player.draw(self.screen, self.camera_y)
        self.draw_hud()

    def run(self):
        """Запускает основной цикл Pygame."""
        while self.state != "quit":
            dt = self.clock.tick(FPS) / 1000
            self.handle_events()

            if self.state == "playing":
                self.update_game(dt)
                self.draw_game()
            elif self.state == "menu":
                self.draw_menu()
            elif self.state == "game_over":
                self.draw_end_screen(False)
            elif self.state == "win":
                self.draw_end_screen(True)

            pygame.display.flip()
            
