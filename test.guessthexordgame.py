from main import update_game_state


def test_correct_guess():
    letters, lives = update_game_state("python", ["p", "y"], "o", 6)

    assert "o" in letters
    assert lives == 6


def test_wrong_guess():
    letters, lives = update_game_state("python", ["p", "y"], "z", 6)

    assert "z" in letters
    assert lives == 5


def test_repeated_guess():
    letters, lives = update_game_state("python", ["p", "y"], "p", 6)

    assert letters == ["p", "y"]
    assert lives == 6