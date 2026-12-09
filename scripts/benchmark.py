from collections import Counter
from time import perf_counter

from game.board import Board
from matches.runner import MatchRunner
from players.random_player import RandomPlayer


def main():

    num_games = 1000

    runner = MatchRunner(board_size=9)

    black = RandomPlayer(seed=42)
    white = RandomPlayer(seed=43)

    results = Counter()

    total_moves = 0

    start = perf_counter()

    for _ in range(num_games):

        result = runner.run(black, white)

        results[result.winner] += 1

        total_moves += result.move_count

    duration = perf_counter() - start

    print("=" * 50)
    print("Gomoku Benchmark")
    print("=" * 50)

    print(f"Games: {num_games}")

    print(
        f"Black wins: {results[Board.BLACK]} "
        f"({results[Board.BLACK] / num_games:.2%})"
    )

    print(
        f"White wins: {results[Board.WHITE]} "
        f"({results[Board.WHITE] / num_games:.2%})"
    )

    print(
        f"Draws: {results[Board.EMPTY]} "
        f"({results[Board.EMPTY] / num_games:.2%})"
    )

    print(f"Total moves: {total_moves}")

    print(
        f"Average moves: "
        f"{total_moves / num_games:.2f}"
    )

    print(f"Duration: {duration:.3f}s")

    print(
        f"Games/sec: "
        f"{num_games / duration:.2f}"
    )

    print(
        f"Moves/sec: "
        f"{total_moves / duration:.2f}"
    )


if __name__ == "__main__":
    main()
