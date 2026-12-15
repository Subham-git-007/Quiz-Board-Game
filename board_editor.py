# imports
from file_io import get_filename, save_board
from prompts import (
    yes_no,
    exiter,
    selector,
    clue_selector
)
from display import (
    BACK_INPUT,
    border,
    header,
    top_decorator,
    print_invalid,
    display_board,
    clue_viewer
)
from custom_classes import Clue, Category, Board



#functions
def new_category_name() -> str | None:
    while True:
        new_name = input(f"Enter NEW CATEGORY NAME ('{BACK_INPUT}' to go back): ").strip()

        if new_name.upper() == BACK_INPUT:
            return None
        if new_name:
            return new_name

        print("CATEGORY NAME cannot be EMPTY.\n"
              f"Please ENTER some characters, or '{BACK_INPUT}' to go BACK.\n")



@top_decorator
def change_category_name(board: Board) -> bool:
    while True:
        print("Changing CATEGORY NAME...")

        index = selector(board, mode="CATEGORY")
        if index is None:
            return False

        name = new_category_name()
        if name is None:
            print("Returning to INDEX SELECTION...\n")
            continue

        board[index].name = name
        for clue in board[index]:
            clue.category_name = name

        print(f"CATEGORY at index({index + 1}) CHANGED successfully to NAME({name}).")
        return True

    return False



@top_decorator
def add_category(board: Board) -> bool:
    print("Adding NEW CATEGORY...")
    name = new_category_name()
    if name is None:
        return False

    board.categories.append(Category(name=name))
    print(f"NEW CATEGORY({name}) ADDED.")
    return True



@top_decorator
def remove_category(board: Board) -> bool:
    if len(board.categories) == 1:
        print("BOARD cannot have less than ONE CATEGORY.")
        return False

    while True:
        print("Removing CATEGORY...")

        index = selector(board, mode="CATEGORY")
        if index is None:
            return False

        category_name = board[index].name
        if yes_no(msg=f"Are you sure you want to REMOVE CATEGORY({category_name})"):
           break

        print(f"CATEGORY({category_name}) was NOT REMOVED.\n"
              f"ENTER another INDEX, or '{BACK_INPUT}' to go BACK.\n")

    del board[index]
    print(f"CATEGORY({category_name}) REMOVED.")
    return True



@top_decorator
def move_category(board: Board) -> bool:
    if not board.categories:
        print("NO CATEGORIES in BOARD.")
        return False

    max_index = len(board)

    while True:
        print("Moving CATEGORY...\n"
              "SELECT the CATEGORY you want to MOVE.")

        index = selector(board, mode="CATEGORY")
        if index is None:
            return False

        if yes_no(msg=f"Are you sure you want to MOVE CATEGORY({board[index]}) at index({index + 1})"):
            break
        print()

    active_category = board.categories.pop(index)

    while True:
        print()
        new_index = input(f"Enter which index[1-{max_index}] CATEGORY({active_category}) at index({index + 1}) is moving to: ")
        if new_index.isnumeric() and 1 <= int(new_index) <= max_index:
            break

        print_invalid(max_index=max_index)

    board.categories.insert(int(new_index) - 1, active_category)
    print(f"CATEGORY({active_category}) MOVED to index({new_index}) from index({index + 1}).")
    return True



def new_clue_value() -> int | None:
    while True:
        new_value = input(f"Enter NEW CLUE VALUE ('{BACK_INPUT}' to go back): ")

        if new_value.upper() == BACK_INPUT:
            return None
        if new_value.isnumeric():
            return int(new_value)

        print(f"INVALID CLUE VALUE.\n"
              f"Please ENTER an INTEGER, or '{BACK_INPUT}' to go BACK.\n")



@top_decorator
def change_row_value(board: Board) -> bool:
    while True:
        print("Changing CLUE VALUES...")

        index = selector(board, mode="CLUE")
        if index is None:
            return False

        value = new_clue_value()
        if value is None:
            print("Returning to INDEX selection...\n")
            continue

        board.change_clues(value, index)
        print(f"CLUES at index({index + 1}) CHANGED successfully to VALUE({value}).")
        return True

    return False



@top_decorator
def add_clues(board: Board) -> bool:
    print("Adding NEW CLUES...")
    value = new_clue_value()
    if value is None:
        return False

    board.add_clues(value)
    print(f"NEW CLUES({value}) ADDED.")
    return True



@top_decorator
def remove_clues(board: Board) -> bool:
    if len(board[0].clues) == 1:
        print("BOARD cannot have less than ONE CLUES.")
        return False

    while True:
        print("Removing CLUES...")

        index = selector(board, mode="CLUE")
        if index is None:
            return False

        clue_value = board[0][index].value
        if yes_no(msg=f"Are you sure you want to REMOVE CLUES({clue_value}) at index({index + 1}):"):
           break

        print(f"CLUE VALUES({clue_value}) at index({index + 1}) were NOT REMOVED.\n"
              f"ENTER another index, or '{BACK_INPUT}' to go BACK.\n")

    board.remove_clues(index)
    print(f"CLUES({clue_value}) at index({index + 1}) REMOVED.")
    return True



@top_decorator
def enter_qa(board: Board) -> bool:
    print(f"TIP: *(VALUE) = CLUE where "
          f"QUESTION={Clue.DEFAULT_QUESTION} and ANSWER={Clue.DEFAULT_ANSWER}.(DEFAULT)")

    made_changes = False

    while True:
        print("\nEntering QUESTION and ANSWER...")

        active_clue = clue_selector(board)
        if active_clue is None:
            print(made_changes)
            if made_changes:
                return True
            else:
                return False

        clue_viewer(clue=active_clue)

        if yes_no(msg="Do you want to EDIT this CLUE"):
            question = input(f"Enter the QUESTION ('{BACK_INPUT}' to SKIP): ")
            answer = input(f"Enter the ANSWER ('{BACK_INPUT}' to SKIP): ")

            if question.upper() != BACK_INPUT and question.strip() != "":
                active_clue.question = question
                made_changes = True
            if answer.upper() != BACK_INPUT and answer.strip() != "":
                active_clue.answer = answer
                made_changes = True
            print(f"QUESTION and ANSWER ENTERED at CATEGORY({active_clue.category_name})->CLUE({active_clue.value})")

        print()
        if not yes_no(msg="Do you want to EDIT other CLUES in the board"):
            return True

        print("Returning to CLUE SELECTION...")



@top_decorator
def rename(board: Board) -> bool:
    print("Renaming BOARD...")

    name = get_filename(mode="BOARD")
    if name is not None and yes_no(msg=f"RENAME BOARD({board.name}) to '{name}'"):
        board.name = name
        return True

    return False



@top_decorator
def reset_board(board: Board) -> bool:
    print("Resetting BOARD...")

    if yes_no(msg="Confirm RESET"):
        board.reset()
        print("The BOARD was RESET.")
        return True

    print("RESET cancelled.")
    return False



def editor(active_board: Board):
    length = len(" 8. ENTER QUESTION and ANSWER to CLUES") + 1
    was_edited = was_saved = False

    while True:
        header(title="BOARD EDITOR")
        display_board(board=active_board)

        border(length)
        print(
            "CATEGORY:\n"
            " 1. CHANGE a CATEGORY's NAME\n"
            " 2. ADD new CATEGORY\n"
            " 3. REMOVE a CATEGORY\n"
            " 4. MOVE a CATEGORY\n"
            "CLUE:\n"
            " 5. CHANGE CLUES' VALUE\n"
            " 6. ADD new CLUES\n"
            " 7. REMOVE CLUES\n"
            " 8. ENTER QUESTION and ANSWER to CLUES\n"
            "OTHER:\n"
            " 9. RENAME BOARD\n"
            "10. RESET Default\n"
            f"11. SAVE BOARD\n"
            "12. EXIT EDITOR"
        )
        choice = input("Enter your choice[1-12]: ")
        border(length)

        match choice:

            case "1":
                if change_category_name(board=active_board):
                    was_edited, was_saved = True, False

            case "2":
                if add_category(board=active_board):
                    was_edited, was_saved = True, False

            case "3":
                if remove_category(board=active_board):
                    was_edited, was_saved = True, False

            case "4":
                if move_category(board=active_board):
                    was_edited, was_saved = True, False

            case "5":
                if change_row_value(board=active_board):
                    was_edited, was_saved = True, False

            case "6":
                if add_clues(board=active_board):
                    was_edited, was_saved = True, False

            case "7":
                if remove_clues(board=active_board):
                    was_edited, was_saved = True, False

            case "8":
                if enter_qa(board=active_board):
                    was_edited, was_saved = True, False

            case "9":
                if rename(board=active_board):
                    was_edited, was_saved = True, False

            case "10":
                if reset_board(board=active_board):
                    was_edited, was_saved = True, False

            case "11":
                print()
                border()
                was_saved = save_board(board=active_board)

            case "12":
                if was_edited and not was_saved:
                    print()
                    border()
                    print("You have unsaved changes.")
                    if save_board(board=active_board):
                        return
                    elif yes_no(msg="EXIT without saving"):
                        return
                elif exiter():
                    return

            case _:
                print_invalid(max_index=12)

        print("Returning to BOARD EDITOR...")
        border()



def main():
    this_board = Board(name="TEST")
    editor(this_board)



if __name__ == "__main__":
    main()