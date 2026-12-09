from game.board import Board
from game.engine import GameEngine
from players.human import HumanPlayer
from players.random_player import RandomPlayer

def render(board: Board):
    symbols = {
        Board.EMPTY: ".",
        Board.BLACK: "X",
        Board.WHITE: "O",
    }

    print()

    print("   " + " ".join(
        str(col) for col in range(board.size)
    ))

    for row in range(board.size):
        cells = " ".join(
            symbols[board.get(row, col)]
            for col in range(board.size)
        )

        print(f"{row:2} {cells}")

    print()



def main():
    engine = GameEngine(size=9)

    players = {
        Board.BLACK: HumanPlayer(),
        Board.WHITE: RandomPlayer(seed=42),
    }

    print("Welcome to Gomoku!")

    while not engine.done:

        render(engine.board)

        print(f"Move: {engine.move_count + 1}")

        player = players[engine.current_player]

        row, col = player.select_move(engine)

        try:
            engine.step(row, col)

        except ValueError as error:
            print(f"Error: {error}")
            continue

    render(engine.board)

    if engine.winner == Board.BLACK:
        print("Black wins!")

    elif engine.winner == Board.WHITE:
        print("White wins!")

    else:
        print("Draw!")

    print(f"Total moves: {engine.move_count}")


if __name__ == "__main__":
    main()
