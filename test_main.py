import pytest
from main import validate_guess, update_game_state


class TestValidateGuess:
    """Test suite for validate_guess function."""
    
    def test_valid_single_letter_lowercase(self):
        """Single lowercase letter should be valid."""
        assert validate_guess("a") is True
    
    def test_valid_single_letter_uppercase(self):
        """Single uppercase letter should be valid."""
        assert validate_guess("Z") is True
    
    def test_invalid_empty_string(self):
        """Empty string should be invalid."""
        assert validate_guess("") is False
    
    def test_invalid_multiple_letters(self):
        """Multiple letters should be invalid."""
        assert validate_guess("ab") is False
    
    def test_invalid_number(self):
        """Numbers should be invalid."""
        assert validate_guess("1") is False
    
    def test_invalid_symbol(self):
        """Symbols should be invalid."""
        assert validate_guess("@") is False
    
    def test_invalid_space(self):
        """Space should be invalid."""
        assert validate_guess(" ") is False


class TestUpdateGameState:
    """Test suite for update_game_state function."""
    
    def test_correct_guess_lives_unchanged(self):
        """Correct guess should not decrease lives."""
        guessed, lives = update_game_state("hello", [], "e", 6)
        assert guessed == ["e"]
        assert lives == 6
    
    def test_wrong_guess_lives_decrease(self):
        """Wrong guess should decrease lives by 1."""
        guessed, lives = update_game_state("hello", [], "z", 6)
        assert guessed == ["z"]
        assert lives == 5
    
    def test_duplicate_guess_no_penalty(self):
        """Duplicate guess should return early without penalty."""
        guessed, lives = update_game_state("hello", ["a"], "a", 6)
        assert guessed == ["a"]
        assert lives == 6
    
    def test_case_insensitivity(self):
        """Uppercase and lowercase should be treated the same."""
        guess1, lives1 = update_game_state("hello", [], "H", 6)
        guess2, lives2 = update_game_state("hello", [], "h", 6)
        assert guess1 == guess2
        assert lives1 == lives2
    
    def test_repeated_letters_in_word(self):
        """Word with repeated letters should match consistently."""
        guessed, lives = update_game_state("hello", [], "l", 6)
        assert "l" in guessed
        assert lives == 6  # "l" is in "hello"
    
    def test_multiple_guesses_accumulate(self):
        """Multiple guesses should accumulate in the list."""
        guessed, lives = update_game_state("hello", ["a", "e"], "l", 5)
        assert guessed == ["a", "e", "l"]
        assert lives == 5
    
    def test_lives_can_go_negative(self):
        """Lives can go negative (behavior depends on caller)."""
        guessed, lives = update_game_state("hello", [], "z", 0)
        assert lives == -1
    
    def test_empty_secret_word(self):
        """Empty secret word edge case."""
        guessed, lives = update_game_state("", [], "a", 6)
        assert guessed == ["a"]
        assert lives == 5  # "a" is not in ""
