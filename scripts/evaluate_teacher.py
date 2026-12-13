from time import perf_counter

from game.board import Board
from game.engine import GameEngine

from players.random_player import RandomPlayer

from teacher.rule_based import RuleBasedPlayer


def main():

    num_games = 100

    teacher = RuleBasedPlayer()

    random_player = RandomPlayer(seed=42)

    wins = 0
    losses = 0
    draws = 0

    total_moves = 0

    teacher_moves = 0
    teacher_time = 0.0

    color_stats = {
        Board.BLACK: {
            "games": 0,
            "wins": 0,
        },
        Board.WHITE: {
            "games": 0,
            "wins": 0,
        },
    }

    start = perf_counter()

    for game_index in range(num_games):

        engine = GameEngine(size=9)

        teacher_color = (
            Board.BLACK
            if game_index % 2 == 0
            else Board.WHITE
        )

        color_stats[teacher_color]["games"] += 1

        while not engine.done:

            if engine.current_player == teacher_color:

                decision_start = perf_counter()

                row, col = teacher.select_move(
                    engine
                )

                teacher_time += (
                    perf_counter() - decision_start
                )

                teacher_moves += 1

            else:

                row, col = random_player.select_move(
                    engine
                )

            engine.step(row, col)

        total_moves += engine.move_count

        if engine.winner == teacher_color:

            wins += 1

            color_stats[teacher_color]["wins"] += 1

        elif engine.winner == Board.EMPTY:

            draws += 1

        else:

            losses += 1

        print(
            f"Game {game_index + 1:3}/{num_games} "
            f"| Wins: {wins} "
            f"| Losses: {losses} "
            f"| Draws: {draws}"
        )

    elapsed = perf_counter() - start

    print("\n" + "=" * 50)

    print("RuleBasedPlayer vs RandomPlayer")

    print("=" * 50)

    print(f"Games             : {num_games}")
    print(f"Wins              : {wins}")
    print(f"Losses            : {losses}")
    print(f"Draws             : {draws}")

    print(
        f"Win rate          : "
        f"{wins / num_games:.2%}"
    )

    print(
        f"Black win rate    : "
        f"{color_stats[Board.BLACK]['wins'] / color_stats[Board.BLACK]['games']:.2%}"
    )

    print(
        f"White win rate    : "
        f"{color_stats[Board.WHITE]['wins'] / color_stats[Board.WHITE]['games']:.2%}"
    )

    print(
        f"Average moves     : "
        f"{total_moves / num_games:.2f}"
    )

    print(
        f"Teacher decision  : "
        f"{teacher_time / teacher_moves * 1000:.3f} ms"
    )

    print(f"Elapsed           : {elapsed:.3f}s")

    print(
        f"Games/sec         : "
        f"{num_games / elapsed:.2f}"
    )


if __name__ == "__main__":

    main()
