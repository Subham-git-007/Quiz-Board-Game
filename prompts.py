#imports
from display import (
    BACK_INPUT,
    border,
    print_invalid,
    formatting_length,
    display_categories,
    display_clues,
    display_teams
)
from custom_classes import Clue, Board



#functions
def yes_no(msg: str) -> bool:
    while True:
        check: str = input(f'{msg}? (Y/N): ').upper()
        if check in ["Y", "YES"]:
            return True
        elif check in ["N", "NO"]:
            return False
        print("Please ENTER Y/YES or N/NO to continue.\n")



def exiter() -> bool:
    print()
    border()
    exit_check = yes_no(msg="Confirm EXIT")
    return exit_check



def selector(board: Board, mode: str) -> int | None:
    column_width = formatting_length(board)
    length = column_width * len(board)
    max_index, display = {
        "CATEGORY": (len(board), display_categories),
        "CLUE": (len(board[0]), display_clues)
    }[mode]

    while True:
        border(length)
        display(board, column_width)
        border(length)

        choice = input(f"Enter a {mode} index[1-{max_index}] ('{BACK_INPUT}' to go BACK): ")
        if choice.upper() == BACK_INPUT:
            return None

        if choice.isnumeric() and 1 <= int(choice) <= max_index:
            return int(choice) - 1

        print_invalid(max_index, show_back=True)
        border()
        print()



def clue_selector(board: Board) -> Clue | None:
    while True:
        category_index = selector(board, mode="CATEGORY")
        if category_index is None:
            return None
        print()

        clue_index = selector(board, mode="CLUE")
        if clue_index is not None:
            return board[category_index][clue_index]

        print("Returning to CATEGORY selector...\n")



def team_selector(teams: dict[str, int]) -> int | None:
    max_index = len(teams)

    while True:
        display_teams(teams)

        choice = input(f"Enter a TEAM index[1-{max_index}] ('{BACK_INPUT}' to go BACK): ")
        if choice.upper() == BACK_INPUT:
            return None

        if choice.isnumeric() and 1 <= int(choice) <= max_index:
            return int(choice) - 1

        print_invalid(max_index, show_back=True)
        border()
        print()




def main():
    this_board = Board(name="TEST")
    selector(board=this_board, mode="CATEGORY")



if __name__ == "__main__":
    main()