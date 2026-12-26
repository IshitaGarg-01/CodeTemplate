"""
Elevator in building: multiple elevators with multi floor request handling, efficient elevator moves wrt requests

Primary Requirements
- 3 Elevators for 10 floors in a building
- Intelligent selection of lift for a request
- User inside can select multiple floors
- No op for floor selected = curr floor
- 2 types of requests, up-down hall calls or user selected destination
- Use step() function to simulate time spent to move to floor.

Scope:
- Concurrent requests

Class Design

RequestTypeEnum
- PICKUP_UP // external person requesting elevator to go up, hall call needs to know passenger
- PICKUP_DOWN // external person requesting elevator to go down, hall call needs to know passenger
- DESTINATION // internal person requesting elevator to go to a floor, calculated based on current floor

Elevator System
- Elevators
- request(floor, RequestTypeEnum)
- step()

Elevator:
- curr floor
- direction
- requests
- add_request(floor)
- step()

DirectionEnum
- UP
- DOWN
- IDLE


"""

from enum import Enum

class DirectionEnum(Enum):
    UP = 1
    DOWN = 2
    IDLE = 3

class RequestTypeEnum(Enum):
    PICKUP_UP = 1
    PICKUP_DOWN = 2
    DESTINATION = 3

class Request:
    def __init__(self, floor, request_type):
        self._floor = floor
        self._request_type = request_type

    def get_floor(self):
        return self._floor

    def get_request_type(self):
        return self._request_type

class Elevator:
    def __init__(self):
        self.curr_floor = 0
        self.direction = DirectionEnum.IDLE
        self.requests = set()

    def add_request(self, request: Request):
        if request.get_floor < 0 or request.get_floor > 9:
            return False
        if request.get_floor == self.curr_floor:
            return True
        if request in self.requests:
            return True
        self.requests.add(request)
        return True

    def has_request_beyond(self, floor):
        for r in self.requests:
            if (self.direction == DirectionEnum.UP and r.get_floor() >= floor and
                r.get_request_type() in [RequestTypeEnum.PICKUP_UP, RequestTypeEnum.DESTINATION]):
                return True
            if (self.direction == DirectionEnum.DOWN and r.get_floor() <= floor and
                r.get_request_type() in [RequestTypeEnum.PICKUP_DOWN, RequestTypeEnum.DESTINATION]):
                return True
        return False

    def has_request_ahead(self):
        for r in self.requests:
            if self.direction == DirectionEnum.UP and r.get_floor() >= self.curr_floor:
                return True
            if self.direction == DirectionEnum.DOWN and r.get_floor() <= self.curr_floor:
                return True
        return False

    def step(self):
        """
        We can strategy here based on the requirements (time efficient, energy efficient)
        This is very similar to disk scheduling algorithms.
        These are:
        - FCFS, SEEK, SCAN, LOOK, CSCAN, CLOOK
        we will use SCAN, going in one direction until requests exhaust and then
        reverse.
        """
        if not self.requests:
            self.direction = DirectionEnum.IDLE
            return

        if self.direction == DirectionEnum.IDLE:
            # Find initial direction based on nearest
            min_dist = 1e9
            nearest = None
            for r in requests:
                dist = abs(self.curr_floor - r.get_floor())
                if dist < min_dist:
                    nearest = r.get_floor()

            self.direction = DirectionEnum.UP if nearest > self.curr_floor else DirectionEnum.DOWN

        pickup_request = Request(self.curr_floor, RequestTypeEnum.PICKUP_UP if self.direction==DirectionEnum.UP else RequestTypeEnum.PICKUP_DOWN)
        destination_request = Request(self.curr_floor, RequestTypeEnum.DESTINATION)
        if pickup_request in self.requests:
            self.requests.discard(pickup_request)
        if destination_request in self.requests:
            self.requests.discard(destination_request)

        if not self.has_request_ahead():
            self.direction = DirectionEnum.DOWN if self.direction == DirectionEnum.UP else DirectionEnum.UP
            return

        if self.direction == DirectionEnum.UP:
            self.curr_floor+=1
        if self.direction == DirectionEnum.DOWN:
            self.curr_floor-=1


class ElevatorSystem:
    def __init__(self):
        self.elevators : list[Elevator] = [Elevator(),
                                           Elevator(),
                                           Elevator()]

    def request_floor(self, floor, request_type: RequestTypeEnum):
        if floor < 0 or floor > 9:
            return False
        if request_type == RequestTypeEnum.DESTINATION:
            return False

        request = Request(floor, request_type)

        best = self.select_best_elevator(request)  # best is an elevator object
        if best is None:
            return False

        return best.add_request(request) # calls elevator.add_request(request)

    def step(self):
        for elevator in self.elevators:
            elevator.step()

    def request_destination_floor(self, elevator, floor):
        request = Request(floor, RequestTypeEnum.DESTINATION)
        return elevator.add_request(request)

    def select_best_elevator(self, request: Request):
        """
        Calculate best elevator that is coming to the floor and going the
        direction of the request, Union the Idle elevators.

        Note: This still has 1 issue, what if the elevator is coming towards the
        floor but to pickup going in another direction. We will return this
        elevator but user will have to wait until that elevator goes in another
        direction and then comes back again.

        To fix this, we should also check if the elevator is coming towards the
        floor but will also reach the requested floor in the journey.

        add a method has_request_beyond()
        """
        moving_elevator = []
        idle_elevator = []

        # 1. moving_elevator: elevators already moving in the requested direction
        # and whose existing journey will reach the requested floor.
        # 2. idle_elevator: elevators with no pending work that can serve the request.
        # 3. fallback elevator: a nearest elevator selected only if neither of the
        # first two categories provides a suitable elevator.
        dir = DirectionEnum.UP if request.get_request_type() == RequestTypeEnum.PICKUP_UP else DirectionEnum.DOWN
        for elevator in self.elevators:
            if(elevator.direction == DirectionEnum.IDLE):
                idle_elevator.append(elevator)

            if elevator.direction != dir:
                continue

                # if elevator already passes the floor which is requesting 
            if ((dir == DirectionEnum.UP and
                 request.get_floor() < elevator.curr_floor) or
                (dir == DirectionEnum.DOWN and
                 request.get_floor() > elevator.curr_floor)):
                continue

            if elevator.has_request_beyond(request.get_floor()):
                moving_elevator.append(elevator)

        if not moving_elevator and not idle_elevator:
            return self.find_nearest(request.get_floor(), self.elevators)

        if not moving_elevator:
            return self.find_nearest(request.get_floor(), idle_elevator)

        return self.find_nearest(request.get_floor(), moving_elevator)

    def find_nearest(self, floor, elevators: list[Elevator]):
        min_dist = abs(elevators[0].curr_floor - floor)
        nearest_elev = elevators[0]
        for elevator in elevators:
            dist = abs(elevator.curr_floor - floor)
            if min_dist > dist:
                min_dist = dist
                nearest_elev = elevator

        return nearest_elev

def main():
    """
    Tick 0: currentFloor=3, direction=UP, requests={Request(5, PICKUP_UP), Request(7, DESTINATION)}
  - Not at a stop, move up
Tick 1: currentFloor=4, direction=UP, requests={Request(5, PICKUP_UP), Request(7, DESTINATION)}
  - Not at a stop, move up
Tick 2: currentFloor=5, direction=UP, requests={Request(5, PICKUP_UP), Request(7, DESTINATION)}
  - At floor 5! Check for Request(5, PICKUP_UP) - found! Remove it
  - requests={Request(7, DESTINATION)}, still have requests ahead, stay UP
  - Don't move this tick (we just stopped)
Tick 3: currentFloor=5, direction=UP, requests={Request(7, DESTINATION)}
  - Not at a stop, move up
Tick 4: currentFloor=6, direction=UP, requests={Request(7, DESTINATION)}
  - Not at a stop, move up
Tick 5: currentFloor=7, direction=UP, requests={Request(7, DESTINATION)}
  - At floor 7! Check for Request(7, DESTINATION) - found! Remove it
  - requests={}, no more requests, go IDLE
  - Don't move this tick
Tick 6: currentFloor=7, direction=IDLE, requests={}
  - No requests, stay idle
Tick 7: currentFloor=7, direction=IDLE, requests={Request(2, PICKUP_DOWN)}
  - requests not empty, pick direction
  - nearest request is floor 2, which is < 7, so direction=DOWN
  - hasRequestsAhead(DOWN)? Yes, Request(2, PICKUP_DOWN) is below us
  - Move down
Tick 8: currentFloor=6, direction=DOWN, requests={Request(2, PICKUP_DOWN)}
  - Not at a stop, move down
Tick 9: currentFloor=5, direction=DOWN, requests={Request(2, PICKUP_DOWN)}
  - Not at a stop, move down
...continues until reaching floor 2...
    """

    elevator_system = ElevatorSystem()
    elevator_system.request_destination_floor(elevator_system.elevators[0], 7)
    elevator_system.step()
    elevator_system.request_floor(5, RequestTypeEnum.PICKUP_UP)
    elevator_system.step()
    elevator_system.step() # <- TicK 0

    elevator_system.step() # <- TicK 1
    elevator_system.step() # <- TicK 2,3

    elevator_system.step() # <- TicK 4
    elevator_system.step() # <- TicK 5,6
    ...





if __name__ == "__main__":
    main()