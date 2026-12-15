#imports
import functools
from custom_classes import Clue, Board, GameState



#GLOBAL
IDEAL_LENGTH = 50
BACK_INPUT = "B"



#Functions
def border(length: int=IDEAL_LENGTH):
    print("*" * length)



def header(title: str, length: int=IDEAL_LENGTH):
    print()
    print()
    print("*" * length)
    print(title.center(length))
    print("*" * length)



def top_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print()
        border()
        return func(*args, **kwargs)
    return wrapper



@top_decorator
def print_invalid(max_index: int, show_back: bool=False):
    back = f", or '{BACK_INPUT}' to go BACK" if show_back else ""
    print(f"INVALID INPUT\n"
          f"Please enter index between 1 and {max_index}{back}.")



def formatting_length(board: Board) -> int:
    max_name = max(len(category.name) for category in board)
    max_score = max(len(str(clue.value)) for category in board for clue in category)
    return max(max_name, max_score) + 5



def display_categories(board: Board, column_width: int):
    print(" ", end="")
    for index in range(1, len(board) + 1):
        print(f"{index:^{column_width}}", end="")
    print("\n ", end="")
    for category in board:
        print(f"{category:^{column_width}}", end="")
    print()



def display_clues(board: Board, column_width: int):
    for index in range(len(board[0])):
        print(index + 1, end= "")
        for category in board:
            print(f"{category[index]:^{column_width}}", end="")
        print()



def display_board(board: Board):
    column_width = formatting_length(board)
    length = column_width * len(board)

    print()
    border(length)
    print(str(board).center(length))
    border(length)
    display_categories(board, column_width)
    border(length)
    display_clues(board, column_width)
    border(length)
    print()



def clue_viewer(clue: Clue, reveal: bool=True):
    length = max(len(clue.category_name), len(str(clue.value)), len(clue.question), len(clue.answer)) + 12

    print()
    border(length)
    print(
        f"CATEGORY -> {clue.category_name}\n"
        f"VALUE    -> {clue.value}\n"
        f"QUESTION -> {clue.question}\n"
        f"ANSWER   -> {clue.answer if reveal else '???'}"
    )
    border(length)



def display_teams(teams: dict[str, int]):
    if not teams:
        print("NO TEAMS were registered.")
        return

    index_width = len(str(len(teams)))
    name_width = max(len(name) for name in teams.keys()) + 1
    score_width = max(len(str(score)) for score in teams.values())
    length = index_width + name_width + score_width + 11

    border(length)
    for index, (name, score) in enumerate(teams.items(), start=1):
        print(f"TEAM {index:>{index_width}}: {name:<{name_width}}-> {score:>{score_width}}")
    border(length)




def display_game(game_state: GameState):
    print()
    display_board(game_state.board)
    display_teams(game_state.teams)
    print()



def main():
    display_teams(teams={"James":100, "Samantha":1000})



if __name__ == "__main__":
    main()