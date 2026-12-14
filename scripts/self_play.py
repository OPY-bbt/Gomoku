from collections import Counter
from time import perf_counter

from game.board import Board
from matches.runner import MatchRunner

from teacher.rule_based import RuleBasedPlayer
from players.exploration import ExplorationPlayer


def main():

    num_games = 100

    runner = MatchRunner(board_size=9)

    black = ExplorationPlayer(
        RuleBasedPlayer(),
        epsilon=0.1,
        seed=42,
    )

    white = ExplorationPlayer(
        RuleBasedPlayer(),
        epsilon=0.1,
        seed=43,
    )

    results = []

    unique_histories = set()

    winners = Counter()

    total_moves = 0

    start = perf_counter()

    for index in range(num_games):

        result = runner.run(black, white)

        results.append(result)

        unique_histories.add(result.history)

        winners[result.winner] += 1

        total_moves += result.move_count

        print(
            f"Game {index + 1:3}/{num_games} "
            f"| Winner: {result.winner_name:5} "
            f"| Moves: {result.move_count:2} "
            f"| Duration: {result.duration:.3f}s"
        )

    elapsed = perf_counter() - start

    print("\n" + "=" * 50)

    print("Self-play Summary")

    print("=" * 50)

    print(f"Games            : {num_games}")
    print(f"Black wins       : {winners[Board.BLACK]}")
    print(f"White wins       : {winners[Board.WHITE]}")
    print(f"Draws            : {winners[Board.EMPTY]}")
    print(f"Unique games     : {len(unique_histories)}")
    print(f"Total moves      : {total_moves}")
    print(f"Average moves    : {total_moves / num_games:.2f}")
    print(f"Elapsed          : {elapsed:.3f}s")
    print(f"Games/sec        : {num_games / elapsed:.2f}")

    print(
        f"Diversity rate   : "
        f"{len(unique_histories) / num_games:.2%}"
    )


if __name__ == "__main__":

    main()
