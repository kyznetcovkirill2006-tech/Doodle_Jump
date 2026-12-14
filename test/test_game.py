import unittest
import pygame
from game.game import Game


class GameTests(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.game = Game("Tester", "normal", 1.0, 3)

    def test_game_starts_on_first_level(self):
        self.assertEqual(self.game.level_number, 1)

    def test_reset_restores_lives_and_score(self):
        self.game.lives = 1
        self.game.score = 100
        self.game.reset_game()
        self.assertEqual(self.game.lives, 3)
        self.assertEqual(self.game.score, 0)


if __name__ == "__main__":
    unittest.main()
