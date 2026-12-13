from time import perf_counter

from game.board import Board
from game.engine import GameEngine

from players.random_player import RandomPlayer

from teacher.recognizer import PatternRecognizer


def create_board(move_count):

    engine = GameEngine(size=9)

    player = RandomPlayer(seed=42)

    for _ in range(move_count):

        if engine.done:
            break

        row, col = player.select_move(engine)

        engine.step(row, col)

    return engine.board


def benchmark(board, rounds=100):

    recognizer = PatternRecognizer()

    moves = board.legal_moves()

    if not moves:
        return

    # Warm-up
    for row, col in moves:

        recognizer.analyze(
            board, row, col, Board.BLACK
        )

        recognizer.analyze(
            board, row, col, Board.WHITE
        )

    total_analyses = (
        rounds * len(moves) * 2
    )

    start = perf_counter()

    for _ in range(rounds):

        for row, col in moves:

            recognizer.analyze(
                board,
                row,
                col,
                Board.BLACK,
            )

            recognizer.analyze(
                board,
                row,
                col,
                Board.WHITE,
            )

    elapsed = perf_counter() - start

    print("-" * 50)

    print(f"Legal moves       : {len(moves)}")

    print(f"Total analyses    : {total_analyses}")

    print(f"Elapsed           : {elapsed:.3f}s")

    print(
        f"Analyses/sec      : "
        f"{total_analyses / elapsed:.2f}"
    )

    print(
        f"Avg analysis      : "
        f"{elapsed / total_analyses * 1000:.4f} ms"
    )

    print(
        f"Avg decision scan : "
        f"{elapsed / rounds * 1000:.4f} ms"
    )


def main():

    print("Gomoku Pattern Recognition Benchmark")

    for move_count in (0, 10, 20, 40):

        print(f"\nRequested board moves: {move_count}")

        board = create_board(move_count)

        benchmark(board)


if __name__ == "__main__":
    main()
