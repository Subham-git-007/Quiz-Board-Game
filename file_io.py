#imports
import os
import json


from prompts import yes_no
from display import (
    BACK_INPUT,
    border,
    print_invalid
)
from file_constants import (
    BOARD_PATH,
    SESSION_PATH,
    EXTENSION,
    FORBIDDEN_ENDINGS,
    FORBIDDEN_SYMBOLS,
    FORBIDDEN_NAMES
)
from custom_classes import (
    Clue,
    Category,
    Board,
    GameState
)



#functions
def invalid_name(name: str) -> bool:
    return (
        not name or
        name.upper() in FORBIDDEN_NAMES or
        name[-1] in FORBIDDEN_ENDINGS or
        any(char in FORBIDDEN_SYMBOLS for char in name)
    )



def get_filename(mode: str) -> str | None:
    path = {"BOARD": BOARD_PATH, "SESSION": SESSION_PATH}[mode]

    while True:
        name = input(f"Enter {mode} name ({BACK_INPUT} to go back): ").strip()

        if name.upper() == BACK_INPUT:
            return None

        if invalid_name(name):
            print(f"INVALID NAME({name}).\n"
                  f"Please ENTER a NAME that follows the WINDOWS naming rules, or '{BACK_INPUT}' to go BACK.\n")
            continue

        file_path = os.path.join(path, name + EXTENSION)

        if not os.path.exists(file_path):
            print(f"File path created: {file_path}.")
            return name

        print(f"{mode}({name}) already EXISTS.")
        if yes_no("OVERWRITE FILE"):
            return name

        print(f"Please ENTER a different NAME, or '{BACK_INPUT}' to go BACK.\n")
        continue



def file_selector(files: list[str]) -> str | None:
    max_index = len(files)

    while True:
        border()
        print("FILES found:")
        for index, file in enumerate(files, start=1):
            print(f"{index}. {file}")
        choice = input(f"Enter a FILE index[1-{max_index}] ('{BACK_INPUT} to go BACK): ")
        border()

        if choice.upper() == BACK_INPUT:
            return None
        if choice.isnumeric() and 1 <= int(choice) <= max_index:
            return files[int(choice) - 1]

        print_invalid(max_index, show_back=True)
        print("Returning to FILE SELECTION...")
        border()
        print()



def choose_file(mode: str) -> str | None:
    path = {"BOARD": BOARD_PATH, "SESSION": SESSION_PATH}[mode]

    print(f"Finding FILES in {path}...")
    board_files = [file for file in os.listdir(path)
                   if os.path.isfile(os.path.join(path, file)) and file.endswith(EXTENSION)]

    if len(board_files) == 0:
        print(f"NO {mode}S FOUND.\n"
              f"Please create and save a NEW {mode} file.")
        return None

    return file_selector(board_files)



def load_board(file_name: str) -> Board | None:
    print(f"Loading BOARD from file({file_name})...")
    file_path = os.path.join(BOARD_PATH, file_name)
    board_name = file_name.removesuffix(EXTENSION)

    try:
        with open(file_path, "r") as file:
            json_board = json.load(file)

        active_board = Board(
            name=board_name,
            categories=[
                Category(
                    name=category["name"],
                    clues=[
                        Clue(
                            category_name=category["name"], value=clue["value"],
                            question=clue["question"], answer=clue["answer"]
                        )
                        for clue in category["clues"]
                    ]
                )
                for category in json_board
            ]
        )

        if not all(len(category) == len(active_board[0]) for category in active_board[1:]):
            print(f"FAILED TO LOAD BOARD({board_name}).\n"
                  f"BOARD is corrupt: Missing CLUES.")
            return None

        print(f"BOARD({board_name}) was loaded.")
        return active_board

    except KeyError:
        print(f"FAILED TO LOAD BOARD({board_name}).\n"
              f"BOARD is corrupt: Missing keys in file.")
    except FileNotFoundError:
        print(f"FAILED TO LOAD BOARD({board_name}).\n"
              f"BOARD was deleted.")
    except json.decoder.JSONDecodeError:
        print(f"FAILED TO LOAD BOARD({board_name}).\n"
              f"INVALID JSON.")




def save_board(board: Board) -> bool:
    board_name = str(board) + EXTENSION
    if not yes_no(msg=f"Do you want to SAVE BOARD({board_name})"):
        return False

    file_path = os.path.join(BOARD_PATH, board_name)
    print(f"Saving BOARD into {file_path}...")

    with open(file_path, "w") as file:
        json_list = [
            {
                "name": category.name,
                "clues": [
                    {"value": clue.value, "question": clue.question, "answer": clue.answer}
                    for clue in category
                ]
            }   for category in board
        ]
        json.dump(json_list, file, indent=2)

    print("SAVED!")
    return True



def save_session(game_state: GameState) -> bool:
    if not yes_no(msg=f"Do you want to SAVE this GAME SESSION"):
        return False

    session_name = get_filename(mode="SESSION")
    if session_name is None:
        return False

    file_path = os.path.join(SESSION_PATH, session_name + EXTENSION)
    print(f"Saving SESSION into {file_path}...")

    with open(file_path, "w") as file:
        json_list = {
            "teams": game_state.teams,
            "board": {
                "board_name": game_state.board.name,
                "categories": [
                    {
                        "category": category.name,
                        "clues": [
                            {
                                "value": clue.value, "question": clue.question,
                                "answer": clue.answer, "revealed": clue.revealed
                            }   for clue in category
                        ]
                    }   for category in game_state.board
                ]
            }
        }

        json.dump(json_list, file, indent=2)

    print("SAVED!")
    return True



def load_session(file_name: str) -> GameState | None:
    print(f"Loading SESSION from file({file_name})...")
    file_path = os.path.join(SESSION_PATH, file_name)
    session_name = file_name.removesuffix(EXTENSION)

    try:
        with open(file_path, "r") as file:
            json_session = json.load(file)
            json_board = json_session["board"]

            game_state = GameState(
                teams=json_session["teams"],
                board=Board(
                    name=json_board["board_name"],
                    categories=[
                        Category(
                            name=category["category"],
                            clues=[
                                Clue(
                                    category_name=category["category"], value=clue["value"],
                                    question=clue["question"], answer=clue["answer"],
                                    revealed=clue["revealed"]
                                )   for clue in category["clues"]
                            ]
                        )   for category in json_board["categories"]
                    ]
                )
            )

        if not all(len(category) == len(game_state.board[0]) for category in game_state.board[1:]):
            print(f"FAILED TO LOAD SESSION({session_name}).\n"
                  "BOARD is corrupt: Missing CLUES.")
            return None

        print(f"SESSION loaded.")
        border()
        return game_state

    except KeyError:
        print(f"FAILED TO LOAD SESSION({session_name}).\n"
              f"SESSION is corrupt: Missing keys in file.")
    except FileNotFoundError:
        print(f"FAILED TO LOAD SESSION({session_name}).\n"
              f"SESSION was deleted.")
    except json.decoder.JSONDecodeError:
        print(f"FAILED TO LOAD SESSION({session_name}).\n"
              f"INVALID JSON.")



def main():
    pass



if __name__ == "__main__":
    main()