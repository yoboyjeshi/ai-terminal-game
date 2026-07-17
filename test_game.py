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

    def test_hazard_shows_x(self):
        """The hazard position should display as ' X ' in the grid."""
        # Place hazard at a known position
        game.hazard_pos[0] = 2
        game.hazard_pos[1] = 2
        output = capture_grid()
        assert " X " in output

    def test_hazard_and_player_separate(self):
        """When hazard and player are on different cells, both should appear."""
        game.hazard_pos[0] = 4
        game.hazard_pos[1] = 4
        output = capture_grid()
        assert " @ " in output
        assert " X " in output


# --- Tests for move_player (hazard collision) ---

class TestHazardCollision:
    """Test that stepping on the hazard triggers GAME_OVER."""

    def setup_method(self):
        reset_all()

    def test_step_on_hazard_returns_game_over(self):
        """Moving onto the hazard should return 'GAME_OVER'."""
        # Place hazard right below the player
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
        # Player should be at the hazard's position when GAME_OVER fires
        assert game.player_pos == [1, 0]


# --- Tests for main (game over in the loop) ---

class TestMainGameOver:
    """Test that the game loop exits on hazard collision."""

    def setup_method(self):
        reset_all()

    def test_game_over_exits_loop(self):
        """Stepping on the hazard should break the game loop."""
        # Place hazard directly below the player
        game.hazard_pos[0] = 0
        game.hazard_pos[1] = 1

        # Patch spawns so reset_game() doesn't overwrite our test positions
        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                # First input is for "Press Enter to start...", then "s" moves down onto hazard
                with patch("builtins.input", side_effect=["", "s", "quit"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print") as mock_print:
                                game.main()
                                calls = [str(c) for c in mock_print.call_args_list]
                                assert any("GAME OVER!" in c for c in calls)

    def test_player_moves_then_hits_hazard(self):
        """Player moves once safely, then hits the hazard on the second move."""
        game.hazard_pos[0] = 1
        game.hazard_pos[1] = 1

        with patch("game.spawn_hazard"):
            with patch("game.spawn_collectible"):
                # "" for Enter, "d" moves right, "s" moves down onto hazard
                with patch("builtins.input", side_effect=["", "d", "s", "quit"]):
                    with patch("game.clear_screen"):
                        with patch("game.draw_grid"):
                            with patch("builtins.print"):
                                game.main()
        assert game.player_pos == [1, 1]
