"""
Traffic Control System manages the intersection of a road. It has 4 traffic lights, one for each direction. Each traffic light can be in one of the following states: RED, YELLOW, GREEN. The system should be able to change the state of the traffic lights based on the following rules:

primary requirements:
- Multiple intersection management, all independent of each other.
- Each traffic light should be in one of the following states: RED, YELLOW, GREEN
- There should be automatic switch after a certain period of time. (configurable)
- Central monitoring system.

Scope:
- Green light override for emergency vehicles.
- Thread safe operations.
- Pedestrian crossing management.

class design:

TrafficLightStateEnum:
- RED
- YELLOW
- GREEN

TrafficLightState:
- change() (switch to next state based on the rules)

TrafficLightStateRed(TrafficLightState):
- change() (switch to green)

TrafficLightStateYellow(TrafficLightState):
- change() (switch to red)

TrafficLightStateGreen(TrafficLightState):
- change() (switch to yellow)

TrafficLight:
- state
- change()
- set_state(state)

TrafficLightController:
- intersection
- run() (thread that will switch the traffic lights based on the rules)

Intersection:
- traffic_lights (a dictionary with direction as key and traffic light as value)
- Controller thread that will switch the traffic lights based on the rules.

TrafficControlSystem:
- insersections
- add_intersection(intersection_id)
- get_intersection(intersection_id)
- monitor() (central monitoring system that will print the state of all the traffic lights in all the intersections)

TrafficMonitoringSystem:
- process_traffic_light_state_change(intersection_id, direction, new_state)

"""

from abc import ABC, abstractmethod
import threading
import time

class TrafficLightStateEnum:
    RED = "RED"
    YELLOW = "YELLOW"
    GREEN = "GREEN"

class TrafficLightState(ABC):
    @abstractmethod
    def __init__(self, traffic_light):
        pass

    @abstractmethod
    def change(self):
        pass

    @abstractmethod
    def get_state_name(self):
        pass

class TrafficLightStateRed(TrafficLightState):
    def __init__(self, traffic_light):
        self.traffic_light = traffic_light

    def change(self):
        self.traffic_light.set_state(TrafficLightStateGreen(self.traffic_light))
        self.traffic_light.notify_state_change(from_state=TrafficLightStateEnum.RED, to_state=TrafficLightStateEnum.GREEN)

    def get_state_name(self):
        return TrafficLightStateEnum.RED

class TrafficLightStateYellow(TrafficLightState):
    def __init__(self, traffic_light):
        self.traffic_light = traffic_light

    def change(self):
        self.traffic_light.set_state(TrafficLightStateRed(self.traffic_light))
        self.traffic_light.notify_state_change(from_state=TrafficLightStateEnum.YELLOW, to_state=TrafficLightStateEnum.RED)

    def get_state_name(self):
        return TrafficLightStateEnum.YELLOW

class TrafficLightStateGreen(TrafficLightState):
    def __init__(self, traffic_light):
        self.traffic_light = traffic_light

    def change(self):
        self.traffic_light.set_state(TrafficLightStateYellow(self.traffic_light))
        self.traffic_light.notify_state_change(from_state=TrafficLightStateEnum.GREEN, to_state=TrafficLightStateEnum.YELLOW)

    def get_state_name(self):
        return TrafficLightStateEnum.GREEN

class TrafficLight:
    def __init__(self, intersection_id, direction, yellow_duration, green_duration, monitor):
        self.intersection_id = intersection_id
        self.direction = direction
        self.state = TrafficLightStateRed(self)
        self.yellow_duration = yellow_duration
        self.green_duration = green_duration
        self.monitor = monitor

    def change(self):
        self.state.change()

    def get_direction(self):
        return self.direction

    def set_state(self, state):
        self.state = state

    def get_state_name(self):
        return self.state.get_state_name()

    def notify_state_change(self, from_state, to_state):
        self.monitor.process_traffic_light_state_change(self.intersection_id, self.direction, from_state, to_state)

class TrafficLightController(threading.Thread):
    def __init__(self, intersection):
        super().__init__(daemon=True)
        self.intersection = intersection
        self.running = True

    def stop(self):
        self.running = False

    def run(self):
        ns_pair = [DirectionEnum.NORTH, DirectionEnum.SOUTH]
        ew_pair = [DirectionEnum.EAST, DirectionEnum.WEST]

        while self.running:
            lights = self.intersection.traffic_lights
            green_duration = lights[DirectionEnum.NORTH].green_duration
            yellow_duration = lights[DirectionEnum.NORTH].yellow_duration

            with self.intersection.lock:
                for direction in ns_pair:
                    lights[direction].change()  # RED -> GREEN
            time.sleep(green_duration)

            with self.intersection.lock:
                for direction in ns_pair:
                    lights[direction].change()  # GREEN -> YELLOW
            time.sleep(yellow_duration)

            with self.intersection.lock:
                for direction in ns_pair:
                    lights[direction].change()  # YELLOW -> RED

                for direction in ew_pair:
                    lights[direction].change()  # RED -> GREEN
            time.sleep(green_duration)

            with self.intersection.lock:
                for direction in ew_pair:
                    lights[direction].change()  # GREEN -> YELLOW
            time.sleep(yellow_duration)

            with self.intersection.lock:
                for direction in ew_pair:
                    lights[direction].change()  # YELLOW -> RED

class DirectionEnum:
    NORTH = "NORTH"
    SOUTH = "SOUTH"
    EAST = "EAST"
    WEST = "WEST"

class Intersection:
    def __init__(self, intersection_id, yellow_duration=2, green_duration=5, monitor=None):
        self.intersection_id = intersection_id
        self.traffic_lights = {
            DirectionEnum.NORTH: TrafficLight(intersection_id, DirectionEnum.NORTH, yellow_duration=yellow_duration, green_duration=green_duration, monitor=monitor),
            DirectionEnum.SOUTH: TrafficLight(intersection_id, DirectionEnum.SOUTH, yellow_duration=yellow_duration, green_duration=green_duration, monitor=monitor),
            DirectionEnum.EAST: TrafficLight(intersection_id, DirectionEnum.EAST, yellow_duration=yellow_duration, green_duration=green_duration, monitor=monitor),
            DirectionEnum.WEST: TrafficLight(intersection_id, DirectionEnum.WEST, yellow_duration=yellow_duration, green_duration=green_duration, monitor=monitor)
        }
        self.controller = TrafficLightController(self)
        self.lock = threading.Lock()

    def handle_emergency_vehicle(self, direction):
        self.controller.stop()
        with self.lock:
            for light in self.traffic_lights:
                if light.get_direction() == direction:
                    light.set_state(TrafficLightStateGreen(light))
                else:
                    light.set_state(TrafficLightStateRed(light))

    def release_emergency(self):
        with self.lock:
            # Reset all traffic lights to RED
            for light in self.traffic_lights:
                light.set_state(TrafficLightStateRed(light))
        self.controller.start()

    def start(self):
        self.controller.start()

class TrafficControlSystem:
    def __init__(self):
        self.intersections = {}
        self.monitor = CentralMonitoringSystem()

    def add_intersection(self, intersection_id, yellow_duration=2, green_duration=5):
        if intersection_id in self.intersections:
            raise ValueError("Intersection already exists")
        intersection = Intersection(intersection_id, yellow_duration, green_duration, self.monitor)
        self.intersections[intersection_id] = intersection

    def start(self):
        for intersection in self.intersections.values():
            intersection.start()

    def get_intersection(self, intersection_id):
        return self.intersections.get(intersection_id)

    def handle_emergency_vehicle(self, intersection_id, direction):
        intersection = self.get_intersection(intersection_id)
        if intersection is None:
            return False
        intersection.handle_emergency_vehicle(direction)
        time.sleep(10)
        intersection.release_emergency()

class CentralMonitoringSystem:
    def process_traffic_light_state_change(self, intersection_id, direction, from_state, to_state):
        print(f"[Intersection {intersection_id}] {direction}: {from_state} -> {to_state}")


if __name__ == "__main__":
    system = TrafficControlSystem()
    system.add_intersection("INT-001", yellow_duration=1, green_duration=3)
    system.add_intersection("INT-002", yellow_duration=2, green_duration=4)

    print("Starting traffic control simulation...")
    print("Press Ctrl+C to stop\n")

    system.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping simulation...")