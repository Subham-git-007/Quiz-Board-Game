#imports
from board_editor import editor
from file_io import (
    get_filename,
    choose_file,
    load_board
)
from prompts import (
    yes_no,
    exiter
)
from display import (
    border,
    header,
    top_decorator,
    print_invalid
)
from custom_classes import Board



#functions
@top_decorator
def edit_new():
    print("Creating new BOARD...")

    board_name = get_filename(mode="BOARD")
    if board_name is None:
        return

    if yes_no(msg=f"Do you want to EDIT BOARD({board_name})"):
        border()
        editor(active_board=Board(name=board_name))



@top_decorator
def edit_saved():
    file_name = choose_file(mode="BOARD")
    if file_name is None:
        return

    if yes_no(msg=f"Do you want to edit BOARD FILE({file_name})"):
        active_board = load_board(file_name)

        if active_board is None:
            return

        border()
        editor(active_board)



def board_manager():
    while True:
        header(title="BOARD MANAGER")
        print(
            "1. EDIT new BOARD\n"
            "2. EDIT saved BOARD\n"
            "3. EXIT BOARD MANAGER"
        )
        choice = input('Enter your choice[1-3]: ')
        border()

        if choice == "1":
            edit_new()

        elif choice == "2":
            edit_saved()

        elif choice == "3":
            if exiter():
                return

        else:
            print_invalid(max_index=3)

        print("Returning to BOARD MANAGER...")
        border()




def main():
    board_manager()



if __name__ == "__main__":
    main()