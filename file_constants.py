#imports
import os



#GLOBALs
BOARD_PATH = os.path.join(os.path.dirname(os.path.realpath(__file__)), "boards")
SESSION_PATH = os.path.join(os.path.dirname(os.path.realpath(__file__)), "sessions")

EXTENSION = ".json"

FORBIDDEN_ENDINGS = {" ", "."}
FORBIDDEN_SYMBOLS = {"<", ">", ":", "\"", "/", "\\", "|", "?", "*", "."}
FORBIDDEN_NAMES = {
    "CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4",
    "COM5", "COM6", "COM7", "COM8", "COM9", "LPT1", "LPT2",
    "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9"
}




def main():
    pass



if __name__ == "__main__":
    main()