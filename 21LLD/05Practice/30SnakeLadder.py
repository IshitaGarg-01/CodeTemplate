import random
from abc import ABC, abstractmethod
from enum import Enum
from typing import List

"""
Functional req:
The game is played on a standard 10x10 board with 100 numbered cells
Support configuration of snakes and ladders with flexible start and end positions
Allow multiple players (minimum two), with turn rotation in round-robin order
Simulate dice rolls with random values between 1 and 6. A player gets an extra turn if they roll a 6
Three 6s in a row forfeits the turn, sending the player back to the position they started the turn from
A player must roll the exact number to land on cell 100 and win the game
Multiple players can occupy the same cell without interaction 

Entities:
Core classes:
-Player: Represents a player in the game, with attributes like name, current position, and methods to roll the dice and move on the board.
-Board: Represents the game board, with attributes like size, snakes, and ladders.
-Game: Manages the game state, player turns, and win conditions.

Enum:
-GameStatus: Enum to represent the current status of the game (e.g., ongoing, won).

Abstract classes:
-SnakeLadder: Snake and Ladder have same functionality so we can create an ABC class with basic functionality and then snake and ladder classes can inherit from it.
-Snake: Represents a snake on the board, with attributes like start and end positions. Inherited from SnakeLadder class.
-Ladder: Represents a ladder on the board, with attributes like start and end positions. Inherited from SnakeLadder class.
"""


class Player:
    def __init__(self,name:str):
        self._name=name
        self._position=1

    def get_name(self):
        return self._name
    
    def get_position(self):
        return self._position


class GameStatus(Enum):
    ONGOING="ongoing"
    WON="won"

class SnakeLadder(ABC):
    def __init__(self,start:int,end:int):
        self._start=start
        self._end=end

    def isvalid(self,start:int,end:int,board_size:int=100):
        if start>=1 and start<=board_size and end>=1 and end<=board_size and start!=end:
            return True
        return False
    
    @abstractmethod
    def get_destination(self):
        pass

class Snake(SnakeLadder):
    def __init__(self,start:int,end:int):
       super().__init__(start,end)

    def get_destination(self):
        if self._start<=self._end:
            raise ValueError("Start position of snake should be greater than end position")
        return self._end

class Ladder(SnakeLadder):
    def __init__(self,start:int,end:int):
       super().__init__(start,end)

    def get_destination(self):
       if self._start>=self._end:
        raise ValueError("Start position of ladder should be less than end position")

        return self._end


class Board:
    def __init__(self,size:int):
        if size < 2:
            raise ValueError("Board size must be at least 2")
        self._size=size
        self._snakes=[]
        self._ladders=[]

    def get_size(self):
        return self._size

    def add_snake(self,snake:Snake):
        if not snake.isvalid(snake._start,snake._end,self._size):
            raise ValueError("Invalid snake position")
        self._snakes.append(snake)

    def add_ladder(self,ladder:Ladder):
        if not ladder.isvalid(ladder._start,ladder._end,self._size):
            raise ValueError("Invalid ladder position")
        self._ladders.append(ladder)

    def check_snake(self,position:int):
        for snake in self._snakes:
            if snake._start==position:
                return snake._end
        return position

    def check_ladder(self,position:int):
        for ladder in self._ladders:
            if ladder._start==position:
                return ladder._end
        return position

    def check_win(self,position:int):
        if position==self._size:
            return True
        return False


class Game:
    def __init__(self,players:List[Player],board:Board):
        if not players or len(players) < 2:
            raise ValueError("At least two players are required")
        self._players=players
        self._board=board
        self._size=board.get_size()
        self._current_position=0
        self._status=GameStatus.ONGOING
        self.current_player=self._players[0]

    def get_current_player(self):
        return self.current_player

    def get_status(self):
        return self._status
    
    def roll_dice(self):
        return random.choice([1,2,3,4,5,6])

    def roll_for_turn(self, player:Player):
        total = 0
        consecutive_sixes = 0

        while True:
            dice_value = self.roll_dice()
            print(f"{player.get_name()} rolled a {dice_value}")

            if dice_value == 6:
                consecutive_sixes += 1
                total += 6

                if consecutive_sixes == 3:
                    print(f"{player.get_name()} rolled 3 consecutive 6s. Turn forfeited.")
                    return 0
            else:
                total += dice_value
                break

        return total

    def find_next_player(self):
        current_index=self._players.index(self.current_player)
        next_index=(current_index+1)%len(self._players)
        self.current_player=self._players[next_index]

    def make_move(self,player:Player):
        if self._status==GameStatus.WON:
            raise ValueError("Game is already won")
        if player!=self.current_player:
            raise ValueError("It's not your turn")

        dice_value = self.roll_for_turn(player)
        player_position_before_move = player.get_position()
        
        if dice_value == 0:
            player._position = player_position_before_move  # Reset to starting position if forfeited
            self.find_next_player()
            return

        print(f"{player.get_name()} rolled a total of {dice_value}")
        new_position=player_position_before_move+dice_value

        if new_position>self._size:
            print(f"{player.get_name()} cannot move beyond {self._size}")
            self.find_next_player()
            return

        if self._board.check_win(new_position):
            self._status=GameStatus.WON
            player._position=self._size
            print(f"{player.get_name()} won the game!")
            return

        new_position=self._board.check_snake(new_position)
        new_position=self._board.check_ladder(new_position)
        player._position=new_position
        print(f"{player.get_name()} moved to {new_position}")

        # Move to next player
        self.find_next_player()

def main():
    player1 = Player("Alice")
    player2 = Player("Bob")
    player3 = Player("Charlie")

    board = Board(100)
    game = Game([player1, player2, player3], board)

    board.add_snake(Snake(14, 7))
    board.add_snake(Snake(31, 26))
    board.add_ladder(Ladder(3, 22))
    board.add_ladder(Ladder(5, 8))

    while game.get_status() == GameStatus.ONGOING:
        player = game.get_current_player()
        game.make_move(player)


if __name__ == "__main__":
    main()

