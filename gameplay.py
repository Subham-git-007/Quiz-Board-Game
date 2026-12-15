#imports
from prompts import (
    yes_no,
    exiter,
    clue_selector,
    team_selector
)
from display import (
    BACK_INPUT,
    border,
    header,
    print_invalid,
    clue_viewer,
    display_teams,
    display_game
)
from custom_classes import Board, GameState



#functions
def get_operation() -> str | None:
    while True:
        operation = input(f"Enter (+) to ADD, (-) to SUBTRACT, (or '{BACK_INPUT}' to go BACK): ")

        if operation.upper() == BACK_INPUT:
            return None
        if operation in {"+", "-"}:
            return operation

        print("INVALID INPUT.\n"
              f"Please ENTER (+) to ADD, (-) to SUBTRACT, or {BACK_INPUT} to go BACK.\n")



def modify_score(teams: dict[str, int], value: int):
    while True:

        index = team_selector(teams)
        if index is None:
            print("Returning to CLUE SELECTION.")
            return

        operation = get_operation()
        if operation is None:
            print("Returning to TEAM SELECTION.")
            continue

        print()
        name = list(teams.keys())[index]

        if operation == "+":
            teams[name] += value
        elif operation == "-":
            teams[name] -= value

        display_teams(teams)
        return



def play(game_state: GameState):
    board, teams = game_state.board, game_state.teams

    while True:
        print()
        clue = clue_selector(board)

        if clue is None:
            return

        clue_viewer(clue, reveal=False)
        print()
        modify_score(teams, value=clue.value)

        if yes_no(msg="REVEAL ANSWER"):
            break

        print("Returning to TEAM SELECTION...")

    clue.revealed = True
    clue_viewer(clue)
    input("Press ENTER to continue...")



def gameplay(game_state: GameState) -> bool:
    while True:
        game_over = game_state.game_over
        if game_over:
            header(title="GAME OVER!")
            print()
            game_state.board = None
            break

        display_game(game_state)

        border()
        print("1. PLAY\n"
              "2. EXIT to TEAM MANAGER")
        choice = input("Enter your choice[1-2]: ")
        border()

        if choice == "1":
            play(game_state)

        elif choice == "2":
            if exiter():
                break

        else:
            print_invalid(max_index=2)

        print("Returning to GAME...")
        border()

    return game_over




def main():
    game_state = GameState(
        board=Board(name="JEOPARDY"),
        teams={"James": 0, "Samantha": 0, "Cole": 0}
    )
    gameplay(game_state)



if __name__ == '__main__':
    main()