#imports
from gameplay import gameplay
from file_io import (
    choose_file,
    load_board,
    save_session,
    load_session
)
from prompts import (
    yes_no,
    exiter,
    team_selector
)
from display import (
    BACK_INPUT,
    border,
    header,
    top_decorator,
    print_invalid,
    display_teams
)
from custom_classes import GameState



#functions
@top_decorator
def register_team(teams: dict[str, int]):
    while True:
        print("Adding TEAMS...")
        name = input(f"Enter TEAM NAME ('{BACK_INPUT}' to go back): ").strip()

        if name.upper() == BACK_INPUT:
            return

        if not name:
            print("TEAM NAME cannot be empty.\n"
                  f"Please ENTER some characters, or {BACK_INPUT} to go back.\n")
            continue
        if name in teams:
            print("This TEAM has already been registered.\n"
                  f"Please ENTER a NEW NAME, or {BACK_INPUT} to go back.\n")
            continue

        teams[name] = 0
        print(f"NEW TEAM({name}) REGISTERED.")
        return



@top_decorator
def remove_teams(teams: dict[str, int]):
    if not teams:
        print("NO TEAMS to REMOVE.")
        return

    while True:
        print("Removing TEAM...")

        index = team_selector(teams)
        if index is None:
            print("Returning to TEAM MANAGER...")
            return

        team_name = list(teams.keys())[index]
        if yes_no(msg=f"Are you sure you want to REMOVE TEAM({team_name})"):
            break

        print(f"TEAM({team_name}) was NOT REMOVED.\n"
              f"ENTER another INDEX, or '{BACK_INPUT}' to go BACK.\n")

    del teams[team_name]
    print(f"TEAM({team_name}) was REMOVED.\n"
          f"Returning to TEAM MANAGER...")



@top_decorator
def select_board(game_state: GameState):
    if game_state.board:
        print(f"BOARD({game_state.board}) was previously SELECTED.")

        if not yes_no(msg="Do you want to SELECT another BOARD?"):
            return

    file_name = choose_file(mode="BOARD")
    if file_name is None:
        return

    game_state.board = load_board(file_name)
    print(f"BOARD({game_state.board}) was SELECTED.")



@top_decorator
def play_saved(game_state: GameState):
    if game_state.board and game_state.teams:
        print(f"A JEOPARDY SESSION is currently in PLAY")

        if not save_session(game_state):
            if not yes_no(msg="LOAD a saved SESSION without saving this SESSION"):
                return

    file_name = choose_file(mode="SESSION")
    if file_name is None:
        return

    session = load_session(file_name)
    if session is None:
        return

    game_state.board = session.board
    game_state.teams = session.teams



@top_decorator
def reset_session(game_state: GameState):
    print("Resetting SESSION...")

    if yes_no(msg="Confirm RESET"):
        game_state.board = None
        game_state.teams = {}
        print("The SESSION was RESET.")
        return

    print("RESET cancelled.")



def session_manager():
    game_state = GameState(teams={})

    while True:
        header(title="SESSION MANAGER")
        print()
        print(f"BOARD: {game_state.board}")
        print()
        display_teams(game_state.teams)
        print()
        border()
        print(
            "START:\n"
            "1. START SESSION\n"
            "TEAM:\n"
            "2. REGISTER TEAM\n"
            "3. REMOVE TEAM\n"
            "BOARD:\n"
            "4. BOARD SELECTION\n"
            "OTHER:\n"
            "5. SAVE this SESSION\n"
            "6. OPEN saved SESSION\n"
            "7. RESET SESSION\n"
            "8. EXIT TEAM MANAGER"
        )
        choice = input("Enter your choice[1-7]: ")
        border()
        match choice:

            case "1":
                if game_state.validate_session():
                    gameplay(game_state)

            case "2":
                register_team(game_state.teams)

            case "3":
                remove_teams(game_state.teams)

            case "4":
                select_board(game_state)

            case "5":
                print()
                border()
                if game_state.validate_session():
                    save_session(game_state)

            case "6":
                play_saved(game_state)

            case "7":
                reset_session(game_state)

            case "8":
                print()
                border()
                if game_state.board and not game_state.game_over:
                    print(f"All CLUES in the BOARD({game_state.board}) have NOT been REVEALED.")
                    if save_session(game_state):
                        return
                    if yes_no(msg="EXIT without saving"):
                        return
                elif exiter():
                    return

            case _:
                print_invalid(max_index=7)

        print("Returning to TEAM MANAGER...")
        border()




def main():
    session_manager()



if __name__ == '__main__':
    main()