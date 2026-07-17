# test_game.py — Tests for game.py
# Run with: pytest test_game.py -v

from unittest.mock import patch
import io
from contextlib import redirect_stdout
import game


# --- Helpers ---

def reset_all():
    """Reset all game state before each test."""
    game.player_pos[0] = 0
    game.player_pos[1] = 0
    game.score = 0
    game.collectible_pos[0] = 3
    game.collectible_pos[1] = 3
    game.hazard_pos[0] = 4
    game.hazard_pos[1] = 4


def capture_grid() -> str:
    """Run draw_grid() and return the printed output as a string."""
    f = io.StringIO()
    with redirect_stdout(f):
        game.draw_grid()
    return f.getvalue()


# --- Tests for spawn_hazard ---

class TestSpawnHazard:
    """Test that the hazard spawns in valid locations."""

    def setup_method(self):
        reset_all()

    def test_hazard_not_on_player(self):
        """The hazard should never spawn on the player."""
        game.spawn_hazard()
        assert [game.hazard_pos[0], game.hazard_pos[1]] != list(game.player_pos)

    def test_hazard_not_on_collectible(self):
        """The hazard should never spawn on the collectible."""
        game.spawn_hazard()
        assert [game.hazard_pos[0], game.hazard_pos[1]] != list(game.collectible_pos)


# --- Tests for draw_grid (hazard display) ---

class TestDrawGridHazard:
    """Test that the hazard appears in the grid output."""

    def setup_method(self):
        reset_all()

    def test_hazard_shows_lava(self):
        """The hazard position should display the lava cliff emoji in the grid."""
        game.hazard_pos[0] = 2
        game.hazard_pos[1] = 2
        output = capture_grid()
        assert game.LAVA in output

    def test_hazard_and_player_separate(self):
        """When hazard and player are on different cells, both should appear."""
        game.hazard_pos[0] = 4
        game.hazard_pos[1] = 4
        output = capture_grid()
        assert game.PLAYER in output
        assert game.LAVA in output


# --- Tests for move_player (hazard collision) ---

class TestHazardCollision:
    """Test that stepping on the hazard triggers GAME_OVER."""

    def setup_method(self):
        reset_all()

    def test_step_on_hazard_returns_game_over(self):
        """Moving onto the hazard should return 'GAME_OVER'."""
        game.hazard_pos[0] = 0
        game.hazard_pos[1] = 1
        result = game.move_player("s")
        assert result == "GAME_OVER"

    def test_hazard_does_not_trigger_on_miss(self):
        """Moving to a safe cell should NOT return 'GAME_OVER'."""
        game.hazard_pos[0] = 4
        game.hazard_pos[1] = 4
        result = game.move_player("s")
        assert result != "GAME_OVER"

    def test_player_position_updates_before_hazard_check(self):
        """The player should move to the hazard cell before game over triggers."""
        game.hazard_pos[0] = 1
        game.hazard_pos[1] = 0
        game.move_player("d")
        assert game.player_pos == [1, 0]


# --- Tests for ask_play_again ---

class TestAskPlayAgain:
    """Test the post-game prompt function."""

    def test_play_again_returns_true(self):
        """Entering 'y' should return True."""
        with patch("builtins.input", return_value="y"):
            assert game.ask_play_again() is True

    def test_dont_play_again_returns_false(self):
        """Entering 'n' should return False."""
        with patch("builtins.input", return_value="n"):
            assert game.ask_play_again() is False

    def test_play_again_accepts_uppercase(self):
        """'Y' should also return True."""
        with patch("builtins.input", return_value="Y"):
            assert game.ask_play_again() is True

    def test_invalid_then_valid(self):
        """Invalid input should be rejected, then valid input accepted."""
        with patch("builtins.input", side_effect=["maybe", "y"]):
            assert game.ask_play_again() is True


# --- Tests for main (game over + restart) ---

class TestMainGameOver:
    """Test the game loop exits on hazard collision and handles restart."""

    def setup_method(self):
        reset_all()

    def test_game_over_exits_loop(self):
        """Stepping on the hazard should break the game loop."""
        game.hazard_pos[0] = 0
        game.hazard_pos[1] = 1

        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                # "" for Enter, "s" onto hazard, "n" to not replay
                with patch("builtins.input", side_effect=["", "s", "n"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print") as mock_print:
                                game.main()
                                calls = [str(c) for c in mock_print.call_args_list]
                                assert any("GAME OVER!" in c for c in calls)

    def test_game_over_then_play_again(self):
        """After game over, choosing 'y' should restart the game."""
        game.hazard_pos[0] = 0
        game.hazard_pos[1] = 1

        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                # "" for Enter, "s" onto hazard, "y" to replay, "quit" to exit
                with patch("builtins.input", side_effect=["", "s", "y", "quit"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print"):
                                game.main()
        # After restart, score should be reset to 0
        assert game.score == 0

    def test_quit_exits_immediately(self):
        """Typing 'quit' should exit without showing the play again prompt."""
        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                with patch("builtins.input", side_effect=["", "quit"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print") as mock_print:
                                game.main()
                                calls = [str(c) for c in mock_print.call_args_list]
                                assert any("Farewell, Dragon Trainer!" in c for c in calls)

    def test_player_moves_then_hits_hazard(self):
        """Player moves once safely, then hits the hazard on the second move."""
        game.hazard_pos[0] = 1
        game.hazard_pos[1] = 1

        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                # "" for Enter, "d" right, "s" down onto hazard, "n" to exit
                with patch("builtins.input", side_effect=["", "d", "s", "n"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print"):
                                game.main()
        assert game.player_pos == [1, 1]
