from matches.runner import MatchRunner

from players.random_player import RandomPlayer


def main():

    runner = MatchRunner(board_size=9)

    black = RandomPlayer(seed=42)

    white = RandomPlayer(seed=43)

    result = runner.run(black, white)

    print(f"Black player: {result.black_player}")
    print(f"White player: {result.white_player}")

    print(f"Winner: {result.winner_name}")
    print(f"Moves: {result.move_count}")
    print(f"Duration: {result.duration:.6f}s")

    print("\nHistory:")

    for index, (row, col, player) in enumerate(
        result.history,
        start=1
    ):
        name = "Black" if player == 1 else "White"

        print(f"{index:2}. {name}: ({row}, {col})")


if __name__ == "__main__":
    main()
