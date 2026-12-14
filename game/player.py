"""Класс персонажа и его движение."""

import pygame
from game.settings import (
    WIDTH, PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_SPEED,
    GRAVITY, JUMP_POWER, SPRING_POWER, CYAN, WHITE
)


class Player:
    """Космонавт, который автоматически подпрыгивает от платформ."""

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.velocity_y = JUMP_POWER
        self.speed = PLAYER_SPEED
        self.alive = True

    def move(self, keys, dt):
        """Перемещает игрока по горизонтали и применяет гравитацию."""
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1

        self.rect.x += int(direction * self.speed * dt)
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        self.velocity_y += GRAVITY * dt
        self.rect.y += int(self.velocity_y * dt)

    def bounce(self, strong=False):
        """Заставляет персонажа прыгнуть вверх."""
        self.velocity_y = SPRING_POWER if strong else JUMP_POWER

    def draw(self, screen, camera_y):
        """Рисует простого космонавта."""
        draw_rect = self.rect.move(0, -camera_y)
        pygame.draw.ellipse(screen, CYAN, draw_rect)
        helmet = pygame.Rect(draw_rect.x + 7, draw_rect.y + 5, 22, 18)
        pygame.draw.ellipse(screen, WHITE, helmet)
        pygame.draw.rect(screen, WHITE,
                         (draw_rect.x + 5, draw_rect.y + 25, 26, 13), border_radius=6)
