import unittest
import wordle_cli
from unittest.mock import patch

class TestWordle(unittest.TestCase):
    # Test determines whether the change_color function properly uses ANSI escape codes
    def test_change_color_green(self):
        letter = "a"
        color = wordle_cli.GREEN

        result = wordle_cli.change_color(letter, color)
        self.assertEqual(result, "\033[32ma\033[0m")

    # Test determines if the code properly scores a correct guess
    def test_score_guess_all_green(self):
        secret = "tests"
        guess = "tests"
        with patch.object(wordle_cli, "SECRET_WORD", secret):
            result = wordle_cli.score_guess(guess)
        expected = ""
        for letter in guess:
            expected += wordle_cli.change_color(letter, wordle_cli.GREEN)

        self.assertEqual(result, expected)

    # Test determines if the code properly scores letters in the wrong spot
    def test_score_guess_all_yellow(self):
        secret = "heart"
        guess = "earth"
        with patch.object(wordle_cli, "SECRET_WORD", secret):
            result = wordle_cli.score_guess(guess)
        expected = ""
        for letter in guess:
            expected += wordle_cli.change_color(letter, wordle_cli.YELLOW)
    
        self.assertEqual(result, expected)

    # Test determines if given multiple letters, the match means no yellow letter
    def test_green_over_yellow_for_duplicates(self):
        secret = "tests"
        guess = "eerie"
        with patch.object(wordle_cli, "SECRET_WORD", secret):
            result = wordle_cli.score_guess(guess)
        expected = "e" + wordle_cli.change_color("e", wordle_cli.GREEN) + "rie"
        self.assertEqual(result, expected)
