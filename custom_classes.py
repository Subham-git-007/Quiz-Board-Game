#class definitions
class Clue:
    DEFAULT_QUESTION = "QUESTION"
    DEFAULT_ANSWER = "ANSWER"

    def __init__(self, category_name: str, value: int, question: str=DEFAULT_QUESTION, answer: str=DEFAULT_ANSWER, revealed: bool=False):
        self.category_name = category_name
        self.value = value
        self.question = question
        self.answer = answer
        self.revealed = revealed


    def __str__(self):
        if self.revealed:
            return "---"
        suffix = "" if self.is_entered else "*"
        return f"{suffix}{self.value}"


    def __format__(self, format_spec):
        return format(str(self), format_spec)


    @property
    def is_entered(self) -> bool:
        return self.question != Clue.DEFAULT_QUESTION and self.answer != Clue.DEFAULT_ANSWER



class Category:
    def __init__(self, name: str, clues: list[Clue]=None):
        self.name = name
        self.clues = clues if clues is not None else [
            Clue(category_name=self.name, value=points)
            for points in range(200, 1001, 200)
        ]


    def __str__(self):
        return self.name


    def __format__(self, format_spec):
        return format(str(self), format_spec)


    def __len__(self):
        return len(self.clues)


    def __iter__(self):
        return iter(self.clues)


    def __getitem__(self, index):
        return self.clues[index]


    def __delitem__(self, index):
        del self.clues[index]


    def sort_clues(self):
        self.clues.sort(key=lambda clue: clue.value)



class Board:
    def __init__(self, name: str, categories: list[Category]=None):
        self.name = name
        self.categories = categories if categories is not None else [
            Category(name=f"CATEGORY({index})") for index in range(1, 7)
        ]


    def __str__(self):
        return self.name


    def __format__(self, format_spec):
        return format(str(self), format_spec)


    def __len__(self):
        return len(self.categories)


    def __iter__(self):
        return iter(self.categories)


    def __getitem__(self, index):
        return self.categories[index]


    def __delitem__(self, index):
        del self.categories[index]


    def reset(self):
        self.categories = [Category(name=f"CATEGORY({index})") for index in range(1, 7)]


    def change_clues(self, value: int, index: int):
        for category in self.categories:
            category[index].value = value
            category.sort_clues()


    def add_clues(self, value: int):
        for category in self.categories:
            category.clues.append(Clue(category_name=category.name, value=value))
            category.sort_clues()


    def remove_clues(self, index: int):
        for category in self.categories:
            del category[index]



class GameState:
    def __init__(self, teams: dict[str, int], board: Board=None):
        self.board = board
        self.teams = teams


    @property
    def game_over(self) -> bool:
        return False if not self.board else all(
            clue.revealed for category in self.board for clue in category
        )


    def validate_session(self) -> bool:
        if not self.teams:
            print("At least ONE TEAM must be REGISTERED.")
            return False
        if not self.board:
            print("BOARD must be SELECTED.")
            return False
        return True



def main():
    pass



if __name__ == "__main__":
    main()