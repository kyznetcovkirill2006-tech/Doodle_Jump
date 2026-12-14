import unittest
import pygame
from game.level import Level


class LevelTests(unittest.TestCase):
    def setUp(self):
        pygame.init()

    def test_level_has_platforms(self):
        level = Level(1)
        self.assertGreater(len(level.platforms), 0)

    def test_higher_level_has_more_platforms(self):
        first = Level(1)
        tenth = Level(10)
        self.assertGreater(len(tenth.platforms), len(first.platforms))

    def test_level_has_goal(self):
        level = Level(4)
        self.assertIsInstance(level.goal_y, int)


if __name__ == "__main__":
    unittest.main()
