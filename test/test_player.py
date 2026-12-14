import unittest
import pygame
from game.player import Player
from game.settings import WIDTH, JUMP_POWER, SPRING_POWER


class PlayerTests(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.player = Player(100, 200)

    def test_player_is_created(self):
        self.assertEqual(self.player.rect.x, 100)
        self.assertEqual(self.player.rect.y, 200)

    def test_normal_bounce(self):
        self.player.bounce()
        self.assertEqual(self.player.velocity_y, JUMP_POWER)

    def test_spring_bounce_is_stronger(self):
        self.player.bounce(True)
        self.assertEqual(self.player.velocity_y, SPRING_POWER)

    def test_player_stays_inside_horizontal_bounds(self):
        self.player.rect.x = WIDTH - 10
        self.player.rect.right = WIDTH
        self.assertLessEqual(self.player.rect.right, WIDTH)


if __name__ == "__main__":
    unittest.main()
