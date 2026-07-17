# game.py — A basic 5x5 grid game
# The player moves around a 5x5 grid using WASD keys.

import os
import random

# --- Constants ---
GRID_SIZE = 5
WIN_SCORE = 10

# --- Player State ---
# The player's position as [column, row]
# (0,0) is the top-left corner of the grid
player_pos = [0, 0]
score = 0
collectible_pos = [0, 0]
hazard_pos = [0, 0]


def spawn_collectible() -> None:
    """Place the collectible at a random position that isn't the player."""
    while True:
        col = random.randint(0, GRID_SIZE - 1)
        row = random.randint(0, GRID_SIZE - 1)
        # Make sure we don't spawn on top of the player
        if [col, row] != player_pos:
            collectible_pos[0] = col
            collectible_pos[1] = row
            break


def spawn_hazard() -> None:
    """Place the hazard at a random position that isn't the player or collectible."""
    while True:
        col = random.randint(0, GRID_SIZE - 1)
        row = random.randint(0, GRID_SIZE - 1)
        # Don't spawn on the player or the collectible
        if [col, row] != player_pos and [col, row] != collectible_pos:
            hazard_pos[0] = col
            hazard_pos[1] = row
            break


def draw_grid() -> None:
    """Draw the grid to the terminal with the player and collectible."""
    print(f"  Score: {score}/{WIN_SCORE}")
    print()
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if col == player_pos[0] and row == player_pos[1]:
                # Player is here
                print(" @ ", end="")
            elif col == collectible_pos[0] and row == collectible_pos[1]:
                # Collectible is here
                print(" * ", end="")
            elif col == hazard_pos[0] and row == hazard_pos[1]:
                # Hazard is here
                print(" X ", end="")
            else:
                # Empty cell
                print(" . ", end="")
        # Move to the next line after each row
        print()
    print()


def clear_screen() -> None:
    """Clear the terminal so the grid re-renders cleanly."""
    os.system("cls" if os.name == "nt" else "clear")


def move_player(direction: str) -> str:
    """Move the player in the given direction (w/a/s/d).
    Returns a status message to display to the player.
    Returns 'GAME_OVER' if the player hits a hazard.
    """
    global score

    # Calculate the new position based on the key pressed
    # W = up (row decreases), S = down (row increases)
    # A = left (col decreases), D = right (col increases)
    col, row = player_pos[0], player_pos[1]

    if direction == "w":
        row -= 1
    elif direction == "s":
        row += 1
    elif direction == "a":
        col -= 1
    elif direction == "d":
        col += 1

    # Check if the new position is inside the grid boundaries
    if col < 0 or col >= GRID_SIZE or row < 0 or row >= GRID_SIZE:
        return "You bumped into the edge of the grid!"

    # All good — update the position
    player_pos[0] = col
    player_pos[1] = row

    # Check if the player hit the hazard
    if player_pos[0] == hazard_pos[0] and player_pos[1] == hazard_pos[1]:
        return "GAME_OVER"

    # Check if the player landed on the collectible
    if player_pos[0] == collectible_pos[0] and player_pos[1] == collectible_pos[1]:
        score += 1
        spawn_collectible()
        return "You collected an item! +1 point!"

    return ""


def reset_game() -> None:
    """Reset all game state for a fresh game."""
    global score
    player_pos[0] = 0
    player_pos[1] = 0
    score = 0
    spawn_collectible()
    spawn_hazard()


def ask_play_again() -> bool:
    """Ask the player if they want to play again.
    Returns True for 'y', False for 'n'.
    Keeps asking until they give a valid answer.
    """
    while True:
        choice = input("Play again? (y/n) > ").strip().lower()
        if choice == "y":
            return True
        elif choice == "n":
            return False
        print("Invalid input. Please enter 'y' or 'n'.")


def main() -> None:
    """Main game loop with restart support."""
    print("=== GRID GAME ===")
    print("You are the @ symbol. Collect the * items, avoid the X hazard!")
    print("Move with W/A/S/D. Type 'quit' to exit.\n")
    input("Press Enter to start...")

    # Outer loop — handles restarting the game
    while True:
        reset_game()

        # Inner loop — the actual gameplay
        while True:
            # 1. Clear screen and draw the grid
            clear_screen()
            draw_grid()

            # 2. Get input from the player
            user_input = input("Action > ").strip().lower()

            # 3. Check if the player wants to quit
            if user_input == "quit":
                print("Thanks for playing!")
                return

            # 4. Handle movement with WASD
            if user_input in ("w", "a", "s", "d"):
                result = move_player(user_input)

                if result == "GAME_OVER":
                    clear_screen()
                    draw_grid()
                    print("GAME OVER!")
                    break  # Exit inner loop → post-game prompt

                if result:
                    print(result)

                # 5. Check win condition
                if score >= WIN_SCORE:
                    clear_screen()
                    draw_grid()
                    print(f"YOU WIN! Final score: {score}/{WIN_SCORE}")
                    print("Congratulations, you collected them all!")
                    break  # Exit inner loop → post-game prompt
            else:
                print("Invalid input. Use W/A/S/D to move or 'quit' to exit.")

        # Post-game prompt — ask to restart or exit
        if ask_play_again():
            print("\nStarting a new game...\n")
        else:
            print("Thanks for playing!")
            return


if __name__ == "__main__":
    main()
