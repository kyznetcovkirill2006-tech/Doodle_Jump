"""Точка входа в игру SPACE HOP."""

import argparse
import pygame
from game.game import Game


def parse_arguments():
    """Читает параметры запуска из командной строки."""
    parser = argparse.ArgumentParser(description="SPACE HOP — космический платформер")
    parser.add_argument("--player", default="Игрок", help="Имя игрока")
    parser.add_argument("--difficulty", choices=["easy", "normal", "hard"],
                        default="normal", help="Сложность игры")
    parser.add_argument("--speed", type=float, default=1.0,
                        help="Множитель скорости (например, 1.2)")
    parser.add_argument("--lives", type=int, default=3,
                        help="Количество жизней")
    return parser.parse_args()


def main():
    args = parse_arguments()
    if args.speed <= 0 or args.lives < 1:
        raise SystemExit("Скорость должна быть больше 0, а количество жизней — не меньше 1.")

    pygame.init()
    game = Game(args.player, args.difficulty, args.speed, args.lives)
    game.run()
    pygame.quit()


if __name__ == "__main__":
    main()
