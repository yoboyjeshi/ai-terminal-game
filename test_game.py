# test_game.py — Tests for game.py
# Run with: pytest test_game.py -v

from unittest.mock import patch, MagicMock
import game


# --- Fixtures ---

def reset_player():
    """Reset the player to the starting position before each test."""
    game.player_pos[0] = 0
    game.player_pos[1] = 0


# --- Tests for move_player ---

class TestMovePlayer:
    """Test the move_player function."""

    def setup_method(self):
        """Runs before every test method in this class."""
        reset_player()

    def test_move_right(self):
        """Pressing 'd' should move the player one cell to the right."""
        result = game.move_player("d")
        assert result == ""
        assert game.player_pos == [1, 0]

    def test_move_left_from_origin_blocked(self):
        """Pressing 'a' at (0,0) should be blocked — can't go left past the edge."""
        result = game.move_player("a")
        assert result == "You bumped into the edge of the grid!"
        assert game.player_pos == [0, 0]

    def test_move_up_from_origin_blocked(self):
        """Pressing 'w' at (0,0) should be blocked — can't go above the top."""
        result = game.move_player("w")
        assert result == "You bumped into the edge of the grid!"
        assert game.player_pos == [0, 0]

    def test_move_down(self):
        """Pressing 's' should move the player one cell down."""
        result = game.move_player("s")
        assert result == ""
        assert game.player_pos == [0, 1]

    def test_move_right_reaches_edge(self):
        """Moving right 4 times from (0,0) should land at (4,0)."""
        for _ in range(4):
            game.move_player("d")
        assert game.player_pos == [4, 0]

    def test_move_right_past_edge_blocked(self):
        """Moving right 5 times from (0,0) should stop at the boundary."""
        for _ in range(4):
            game.move_player("d")
        result = game.move_player("d")
        assert result == "You bumped into the edge of the grid!"
        assert game.player_pos == [4, 0]

    def test_move_down_reaches_bottom(self):
        """Moving down 4 times from (0,0) should land at (0,4)."""
        for _ in range(4):
            game.move_player("s")
        assert game.player_pos == [0, 4]

    def test_move_down_past_bottom_blocked(self):
        """Moving down 5 times from (0,0) should stop at the boundary."""
        for _ in range(4):
            game.move_player("s")
        result = game.move_player("s")
        assert result == "You bumped into the edge of the grid!"
        assert game.player_pos == [0, 4]

    def test_move_in_all_four_directions(self):
        """Move right, down, left, up — should end back at (0,0)."""
        game.move_player("d")
        game.move_player("s")
        game.move_player("a")
        game.move_player("w")
        assert game.player_pos == [0, 0]


# --- Tests for draw_grid ---

class TestDrawGrid:
    """Test the draw_grid function."""

    def setup_method(self):
        reset_player()

    def test_player_at_origin(self):
        """The @ symbol should appear in the top-left cell when at (0,0)."""
        # capsys captures anything printed to stdout
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            game.draw_grid()
        output = f.getvalue()
        assert " @ " in output

    def test_grid_has_five_rows(self):
        """The grid should produce 5 rows of grid output (plus a score line)."""
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            game.draw_grid()
        lines = [line for line in f.getvalue().splitlines() if line.strip()]
        # 1 score line + 5 grid rows = 6 total non-empty lines
        assert len(lines) == 6


# --- Tests for main (game loop) ---

class TestMain:
    """Test the main game loop."""

    def setup_method(self):
        reset_player()

    def test_quit_exits_loop(self):
        """Typing 'quit' should exit the game loop."""
        with patch("builtins.input", return_value="quit"):
            with patch("game.clear_screen"):
                with patch("game.draw_grid"):
                    # main() should not raise any exception
                    game.main()

    def test_move_right_then_quit(self):
        """Moving right once then quitting should put player at (1,0)."""
        with patch("builtins.input", side_effect=["", "d", "quit"]):
            with patch("game.clear_screen"):
                with patch("game.draw_grid"):
                    game.main()
        assert game.player_pos == [1, 0]
