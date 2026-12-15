"""
This module acts as the entry point for the JEOPARDY application.
This module handles directory setup, and program initialization
"""

#imports
import os, sys

from board_manager import board_manager
from session_manager import session_manager
from prompts import exiter
from display import (
    header,
    border,
    print_invalid
)
from file_constants import BOARD_PATH, SESSION_PATH



#functions
def initial_setup() -> bool:
    """Initializes required directories if necessary"""
    print("Running Initial Setup...")
    try:
        for path in (BOARD_PATH, SESSION_PATH):
            os.makedirs(path, exist_ok=True)
    except OSError as e:
        print(f"Setup Failed: {e}")
        return False
    print("Setup complete.")
    return True



def main():
    while True:
        header(title="WELCOME TO JEOPARDY!!!")
        print(
            "1. EDIT BOARDS\n"
            "2. PLAY JEOPARDY\n"
            "3. EXIT GAME."
        )
        choice = input('Enter your choice[1-3]: ')
        border()

        if choice == "1":
            board_manager()

        elif choice == "2":
            session_manager()

        elif choice == "3":
            if exiter():
                break

        else:
            print_invalid(max_index=3)

        print("Returning to MAIN MENU...")
        border()

    border()
    header(title="THANK YOU FOR PLAYING JEOPARDY!!!")



if __name__ == '__main__':
    if not initial_setup():
        sys.exit(1)
    main()