"""Создание уровней, платформ, кристаллов и опасностей."""

import random
import pygame
from game.settings import WIDTH, HEIGHT, GREEN, BLUE, PURPLE, YELLOW, RED


class Platform:
    """Платформа одного из четырёх типов."""

    def __init__(self, x, y, kind="normal", level=1):
        self.rect = pygame.Rect(x, y, 85, 14)
        self.kind = kind
        self.start_x = x
        self.direction = 1
        self.speed = 55 + level * 8

    def update(self, dt):
        """Двигает платформы типа moving."""
        if self.kind == "moving":
            self.rect.x += int(self.direction * self.speed * dt)
            if self.rect.left < 0 or self.rect.right > WIDTH:
                self.direction *= -1
                self.rect.x += int(self.direction * self.speed * dt)

    def draw(self, screen, camera_y):
        colors = {
            "normal": GREEN,
            "moving": BLUE,
            "fragile": (220, 170, 100),
            "spring": PURPLE,
        }
        rect = self.rect.move(0, -camera_y)
        pygame.draw.rect(screen, colors[self.kind], rect, border_radius=6)
        if self.kind == "spring":
            pygame.draw.rect(screen, YELLOW,
                             (rect.centerx - 8, rect.y - 7, 16, 7), border_radius=3)


class Level:
    """Хранит объекты одного уровня и постепенно повышает сложность."""

    def __init__(self, number, difficulty="normal"):
        self.number = number
        self.difficulty = difficulty
        self.platforms = []
        self.crystals = []
        self.meteors = []
        self.goal_y = self.create_level()

    def create_level(self):
        """Создаёт маршрут из платформ до финишного портала."""
        random.seed(self.number * 100)
        gap = 82 + self.number * 3
        if self.difficulty == "easy":
            gap -= 8
        elif self.difficulty == "hard":
            gap += 8

        y = HEIGHT - 70
        x = WIDTH // 2 - 42
        self.platforms.append(Platform(x, y, "normal", self.number))

        count = 13 + self.number * 3
        for index in range(1, count + 1):
            y -= gap
            x = max(10, min(WIDTH - 95, x + random.randint(-150, 150)))

            kind = "normal"
            if self.number >= 3 and index % 5 == 0:
                kind = "moving"
            if self.number >= 5 and index % 6 == 0:
                kind = "fragile"
            if self.number >= 2 and index % 7 == 0:
                kind = "spring"

            self.platforms.append(Platform(x, y, kind, self.number))

            if index % 3 == 0:
                self.crystals.append(pygame.Rect(x + 35, y - 45, 16, 16))

            if self.number >= 5 and index % 5 == 0:
                self.meteors.append(pygame.Rect(
                    random.randint(40, WIDTH - 70), y - 100, 28, 28
                ))

        self.goal_y = y - gap
        return self.goal_y

    def update(self, dt):
        for platform in self.platforms:
            platform.update(dt)

    def draw(self, screen, camera_y):
        for platform in self.platforms:
            platform.draw(screen, camera_y)

        for crystal in self.crystals:
            rect = crystal.move(0, -camera_y)
            pygame.draw.circle(screen, YELLOW, rect.center, 9)
            pygame.draw.circle(screen, WHITE, rect.center, 4)

        for meteor in self.meteors:
            rect = meteor.move(0, -camera_y)
            pygame.draw.circle(screen, RED, rect.center, 14)
            pygame.draw.circle(screen, YELLOW, rect.center, 5)

        portal = pygame.Rect(WIDTH // 2 - 35, self.goal_y - 55, 70, 55)
        pygame.draw.ellipse(screen, PURPLE, portal.move(0, -camera_y), 5)
        pygame.draw.ellipse(screen, CYAN, portal.move(0, -camera_y).inflate(-18, -12), 3)
