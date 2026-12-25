"""

TicTacToe is a game
    Two players take turns to mark a 3x3 grid with X and O.
    player wins when he is able to place 3 of his marks in a row, column, or diagonal.
    if the board is full and no player has won, the game is a draw.
    Error handling:
    - player can make move only if the cell is empty.
    - player can't make move if the game is already won or drawn.
    - player can't move out of turn.
    Scope boundries:
    - UI: do it.
    - Undo: do it.
    - Reset: do it.
    - Board size configurable: do it.
    - Concurrent games: do it.
    - Bot: do it.
    - ScoreBoard: do it.

Entities:
    Board
    Player
    Bot
    Game
    ScoreBoard
    GameManager
"""

from enum import Enum
import random
import uuid

class Player:
    def __init__(self, name: str, mark: str):
        self._name = name
        self._mark = mark

    def get_name(self):
        return self._name

    def get_mark(self):
        return self._mark



class GameState(Enum):
    PLAYING = "playing"
    WON = "won"
    DRAW = "draw"



class Board:
    def __init__(self, size: int):
        self._size = size
        self._board = [["" for _ in range(size)] for _ in range(size)]

    def isvalid(self, row: int, col: int):
        if row < 0 or row >= self._size or col < 0 or col >= self._size:
            return False
        return self._board[row][col] == ""

    def place_mark(self, row: int, col: int, mark: str):
        if not self.isvalid(row, col):
            return False
        self._board[row][col] = mark
        return True

    def remove_mark(self, row: int, col: int):
        if row < 0 or row >= self._size or col < 0 or col >= self._size:
            return False
        self._board[row][col] = ""

    def check_win(self, row: int, col: int, mark: str):

        # We can do this in O(1) by using counters for each direction.
        # if any counter reaches size, we have a winner.
        # self._rows = [0] * self._size
        # self._cols = [0] * self._size
        # self._diags = 0
        # self._anti_diags = 0

        col_win=True
        for j in range(self._size):
            if self._board[row][j]!=mark:
                col_win=False
                break
        if col_win:
            return True
        
        row_win=True
        for i in range(self._size):
            if board[i][col]!=mark:
                row_win=False
                break

        if row_win:
            return True

        left_diag_win=True
        for i in range(self._size):
            if self._board[i][i]!=mark:
                left_diag_win=False
                break
        if left_diag_win:
            return True

        right_diag_win=True
        for i in range(self._size):
            if self._board[i][self._size-1-i]!=mark:
                right_diag_win=False
                break
        if right_diag_win:
            return True
        
        return False

    def is_full(self):
        return all(all(cell != "" for cell in row) for row in self._board)

    def get_random_empty_cell(self):
        empty_cells = []
        for i in range(self._size):
            for j in range(self._size):
                if self._board[i][j] == "":
                    empty_cells.append((i, j))
        return random.choice(empty_cells)

    def display(self):
        for row in self._board:
            print(" | ".join(row))
            print("-" * (4 * self._size - 1))
        print()



class Game:
    def __init__(self, size: int, player1: Player, player2: Player, observers: List[GameObserver]):
        self._id = str(uuid.uuid4())
        self._size = size
        self._board = Board(size)
        self._player1 = player1
        self._player2 = player2
        self._current_player = self._player1
        self._state = GameState.PLAYING
        self._winner = None
        self._history = []
        self._observers = observers

    def get_id(self):
        return self._id

    def get_winner(self):
        return self._winner

    def get_state(self):
        return self._state

    def get_current_player(self):
        return self._current_player

    def makemove(self, row: int, col: int, player: Player):
        if not self._board.isvalid(row, col):
            return False

        self._board.place_mark(row, col, self._current_player.get_mark())
        self._history.append((row, col, self._current_player.get_mark()))

        if self._board.check_win(row, col, self._current_player.get_mark()):
            self._state = GameState.WON
            self._winner = self._current_player
        elif self._board.is_full():
            self._state = GameState.DRAW
        else:
            self._current_player = (
                self._player2 if self._current_player == self._player1
                else self._player1)

        return True

    def reset(self):
        self._board = Board(self._size)
        self._current_player = self._player1
        self._state = GameState.PLAYING
        self._winner = None
        self._history = []

    def display(self):
        self._board.display()

    def undo(self):
        if not self._history:
            return False
        row, col, mark = self._history.pop()
        self._board.remove_mark(row, col)
        self._current_player = (
            self._player2 if self._current_player == self._player1
            else self._player1)
        self._state = GameState.PLAYING
        self._winner = None
        return True

    def notify(self):
        for observer in self._observers:
            observer.update(self)

class Bot(Player):
    def __init__(self, name: str, mark: str):
        super().__init__(name, mark)

    def choose_move(self, board: "Board"):
        return board.get_random_empty_cell()


class GameManager:
    _instance : Optional[GameManager] = None
    _lock = threading.Lock()

    def __init__(self):
        self._games = {}
        self._observers = []

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def create_game(self, size: int, player1: Player, player2: Player):
        game = Game(size, player1, player2, self._observers)
        self._games[game.get_id()] = game
        return game

    def get_game(self, id: str):
        if id not in self._games:
            return None
        return self._games[id]

    def delete_game(self, id: str):
        if id not in self._games:
            return False
        del self._games[id]

    def list_games(self):
        return list(self._games.keys())

    def add_observer(self, observer: GameObserver):
        self._observers.append(observer)

class GameObserver(ABC):
    @abstractmethod
    def update(self, game: Game):
        pass

class ScoreBoard(GameObserver):
    _instance : Optional[ScoreBoard] = None
    _lock = threading.Lock()

    def __init__(self):
        self._scores = {}

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def update(self, game: Game):
        if game.get_winner() is not None:
            self._scores[game.get_winner().get_name()] += 1
        else:
            self._scores[game.get_current_player().get_name()] += 1

game_mgr = GameManager.get_instance()
score_board = ScoreBoard.get_instance()
game_mgr.add_observer(score_board)
player1 = Player("Player 1", "X")
player2 = Player("Player 2", "O")
game1 = game_mgr.create_game(3, player1, player2)
player3 = Player("Player 3", "X")
player4 = Bot("Bot", "O")
game2 = game_mgr.create_game(3, player3, player4)
games = game_mgr.list_games()
print(games)
game1 = game_mgr.get_game(games[0])
game2 = game_mgr.get_game(games[1])

game1.makemove(0,0,game1.get_current_player())
game1.makemove(0,1,game1.get_current_player())
game1.makemove(0,2,game1.get_current_player())
game1.display()
game1.undo()
game1.display()


game2.makemove(0,0,game2.get_current_player())
game2.makemove(0,1,game2.get_current_player())
game2.makemove(0,2,game2.get_current_player())
game2.makemove(1,0,game2.get_current_player())
game2.makemove(1,1,game2.get_current_player())
game2.makemove(1,2,game2.get_current_player())
game2.makemove(2,0,game2.get_current_player())
game2.makemove(2,1,game2.get_current_player())
game2.makemove(2,2,game2.get_current_player())
game2.display()
print(game2.get_state())
print(game2.get_winner())



