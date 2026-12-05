"""
Parking Lot is a place where vehicles can be parked. It has a certain number of parking spaces, and each space can accommodate one vehicle. The parking lot can be represented as a grid, where each cell represents a parking space. The parking lot can be managed using a class that provides methods to park and unpark vehicles, as well as to check the availability of parking spaces.

Primary Requirements:
- ParkingLot is multiple levels, each level can have different number of parking spaces.
- It should support different types of vehicles (e.g., cars, motorcycles, trucks) and allocate parking spaces accordingly.
- Automatic assignment of parking spaces based on the type of vehicle and availability.
- Issue a parking ticket when a vehicle is parked, which includes the entry time and the parking space number.
- Fee calculation based on the duration of parking and the type of vehicle.
- Ability to display the current status of the parking lot, including occupied and available spaces.

Scope:
- Bikes can be parked only in Small spaces.
- Cars can be parked in Medium or Large spaces.
- Trucks can be parked only in Large spaces.
- Support different pricing stragegies
- Concurrent parking and unparking of vehicles should be handled efficiently

class design:

VehicleSizeEnum (Enum)
- SMALL
- MEDIUM
- LARGE

ParkingSizeEnum (Enum)
- SMALL
- MEDIUM
- LARGE

Vehicle (abstract class)
- license_plate: str
- size

Truck(Vehicle)
- size = VehicleSizeEnum.LARGE
Car(Vehicle)
- size = VehicleSizeEnum.MEDIUM
Bike(Vehicle)
- size = VehicleSizeEnum.SMALL

ParcingTicket
- ticket_id: str
- vehicle: Vehicle
- entry_time: datetime
- level_number: int
- parking_space_number: int

ParkingSpace
- space_number: int
- size: ParkingSizeEnum
- is_occupied: bool
- park_vehicle(vehicle: Vehicle) -> bool
- unpark_vehicle() -> None

ParkingLevel
- level_number: int
- parking_spaces: List[ParkingSpace]
- park_vehicle(vehicle: Vehicle) -> bool
- select_parking_space_for_vehicle(vehicle: Vehicle) -> ParkingSpace
- unpark_vehicle(ticket: ParkingTicket) -> None
- display_status() -> None

ParkingLot
- levels: List[ParkingLevel]
- PricingStrategy: PricingStrategy
- park_vehicle(vehicle: Vehicle) -> ParkingTicket
- select_level_for_vehicle(vehicle: Vehicle) -> ParkingLevel
- unpark_vehicle(ticket: ParkingTicket) -> None
- calculate_fee(ticket: ParkingTicket) -> float
- display_status() -> None

PricingStrategy (abstract class)
- calculate_fee(duration: timedelta, vehicle_size: VehicleSizeEnum) -> float

FlatRatePricingStrategy(PricingStrategy)
- flat_rate: float
- calculate_fee(duration: timedelta, vehicle_size: VehicleSizeEnum) -> float

HourlyRatePricingStrategy(PricingStrategy)
- hourly_rate: float
- calculate_fee(duration: timedelta, vehicle_size: VehicleSizeEnum) -> float

HourlyRateWithVehicleTypePricingStrategy(PricingStrategy)
- hourly_rate: float
- vehicle_type_multiplier: Dict[VehicleSizeEnum, float]
- calculate_fee(duration: timedelta, vehicle_size: VehicleSizeEnum) -> float

"""

from abc import ABC, abstractmethod
from enum import Enum
from datetime import datetime, timedelta

class VehicleSizeEnum(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3

class ParkingSizeEnum(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3

class Vehicle(ABC):
    def __init__(self, license_plate: str):
        self.license_plate = license_plate

    def get_size(self) -> VehicleSizeEnum:
        pass

class Truck(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate)
        self.size = VehicleSizeEnum.LARGE

    def get_size(self) -> VehicleSizeEnum:
        return self.size

class Car(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate)
        self.size = VehicleSizeEnum.MEDIUM

    def get_size(self) -> VehicleSizeEnum:
        return self.size

class Bike(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate)
        self.size = VehicleSizeEnum.SMALL

    def get_size(self) -> VehicleSizeEnum:
        return self.size

class ParkingTicket:
    def __init__(self, ticket_id: str, vehicle: Vehicle, entry_time: datetime, level: ParkingLevel, parking_space: ParkingSpace):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.entry_time = entry_time
        self.level = level
        self.parking_space = parking_space

    def print_ticket(self):
        print(f"Ticket ID: {self.ticket_id}")
        print(f"Vehicle License Plate: {self.vehicle.license_plate}")
        print(f"Entry Time: {self.entry_time}")
        print(f"Level Number: {self.level.level_number}")
        print(f"Parking Space Number: {self.parking_space.space_number}")

class ParkingSpace:
    def __init__(self, space_number: str, size: ParkingSizeEnum):
        self.space_number = space_number
        self.size = size
        self.is_occupied = False
        self.parked_vehicle = None

    def park_vehicle(self, vehicle: Vehicle) -> bool:
        if self.is_occupied:
            return False
        if vehicle.get_size().value > self.size.value:
            return False
        self.parked_vehicle = vehicle
        self.is_occupied = True
        return True

    def unpark_vehicle(self) -> None:
        self.parked_vehicle = None
        self.is_occupied = False

class ParkingLevel:
    def __init__(self, level_number: str, parking_spaces: list):
        self.level_number = level_number
        self.parking_spaces = parking_spaces

    def park_vehicle(self, parking_space: ParkingSpace, vehicle: Vehicle) -> bool:
        return parking_space.park_vehicle(vehicle)

    def get_unoccupied_space(self, size: ParkingSizeEnum) -> ParkingSpace:
        for space in self.parking_spaces:
            if space.size == size and not space.is_occupied:
                return space
        return None

    def select_space_for_size(self, vehicle_size: VehicleSizeEnum) -> ParkingSpace:
        if vehicle_size == VehicleSizeEnum.SMALL:
            return self.get_unoccupied_space(ParkingSizeEnum.SMALL)
        elif vehicle_size == VehicleSizeEnum.MEDIUM:
            space = self.get_unoccupied_space(ParkingSizeEnum.MEDIUM)
            if space:
                return space
            return self.get_unoccupied_space(ParkingSizeEnum.LARGE)
        elif vehicle_size == VehicleSizeEnum.LARGE:
            return self.get_unoccupied_space(ParkingSizeEnum.LARGE)
        return None

    def select_parking_space_for_vehicle(self, vehicle: Vehicle) -> ParkingSpace:
        return self.select_space_for_size(vehicle.get_size())

    def unpark_vehicle(self, parking_space: ParkingSpace) -> None:
        parking_space.unpark_vehicle()

class ParkingLot:
    def __init__(self, levels: list, pricing_strategy):
        self.levels = levels
        self.pricing_strategy = pricing_strategy
        self.tickets = {}

    def select_level_for_vehicle(self, vehicle: Vehicle) -> ParkingLevel:
        for level in self.levels:
            space = level.select_parking_space_for_vehicle(vehicle)
            if space:
                return (level, space)
        return (None, None)

    def park_vehicle(self, vehicle: Vehicle) -> ParkingTicket:
        level, parking_space = self.select_level_for_vehicle(vehicle)
        if not level:
            print("No available parking space for this vehicle.")
            return None
        if not parking_space:
            print("No available parking space for this vehicle.")
            return None
        level.park_vehicle(parking_space, vehicle)
        ticket_id = f"{vehicle.license_plate}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        ticket = ParkingTicket(ticket_id, vehicle, datetime.now(), level, parking_space)
        self.tickets[ticket_id] = ticket
        ticket.print_ticket()
        return ticket

    def unpark_vehicle(self, ticket_id: str, payment_strategy: PaymentStrategy) -> None:
        ticket = self.tickets.get(ticket_id, None)
        if not ticket:
            print("Invalid ticket ID.")
            return

        fee = self.calculate_fee(ticket_id)
        print(f"Parking fee for ticket {ticket_id}: ${fee:.2f}")

        self.set_payment_strategy(payment_strategy)
        self.payment_strategy.process_payment(fee)

        level = ticket.get_level()
        parking_space = ticket.get_parking_space()
        level.unpark_vehicle(parking_space)
        del self.tickets[ticket_id]

    def calculate_fee(self, ticket_id: str) -> float:
        if self.pricing_strategy is None:
            print("No pricing strategy defined.")
            return 0.0
        return self.pricing_strategy.calculate_fee(ticket_id)

    def display_status(self) -> None:
        for level in self.levels:
            print(f"Level {level.level_number}:")
            for space in level.parking_spaces:
                status = "Occupied" if space.is_occupied else "Available"
                print(f"  Space {space.space_number} ({space.size.name}): {status}")

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_fee(self, ticket_id: str) -> float:
        pass

class FlatRatePricingStrategy(PricingStrategy):
    def __init__(self, flat_rate: float):
        self.flat_rate = flat_rate

    def calculate_fee(self, ticket_id: str) -> float:
        return self.flat_rate

class HourlyRatePricingStrategy(PricingStrategy):
    def __init__(self, parking_lot, hourly_rate: float):
        self.parking_lot = parking_lot
        self.hourly_rate = hourly_rate

    def calculate_fee(self, ticket_id: str) -> float:
        ticket = self.parking_lot.tickets.get(ticket_id, None)
        if not ticket:
            print("Invalid ticket ID.")
            return 0.0
        duration = datetime.now() - ticket.entry_time
        hours = duration.total_seconds() / 3600
        return self.hourly_rate * hours

class HourlyRateWithVehicleTypePricingStrategy(PricingStrategy):
    def __init__(self, parking_lot, hourly_rate: float, vehicle_type_multiplier: dict):
        self.parking_lot = parking_lot
        self.hourly_rate = hourly_rate
        self.vehicle_type_multiplier = vehicle_type_multiplier

    def calculate_fee(self, ticket_id: str) -> float:
        ticket = self.parking_lot.tickets.get(ticket_id, None)
        if not ticket:
            print("Invalid ticket ID.")
            return 0.0
        duration = datetime.now() - ticket.entry_time
        hours = duration.total_seconds() / 3600
        vehicle_size = ticket.vehicle.get_size()
        multiplier = self.vehicle_type_multiplier.get(vehicle_size, 1.0)
        return self.hourly_rate * hours * multiplier

class PaymentStrategy(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> None:
        pass

class CreditCardPaymentStrategy(PaymentStrategy):
    def process_payment(self, amount: float) -> None:
        print(f"Processing credit card payment of ${amount:.2f}")

class UPIPaymentStrategy(PaymentStrategy):
    def process_payment(self, amount: float) -> None:
        print(f"Processing UPI payment of ${amount:.2f}")






"""

Above code can be optimized a lot.

- Use queues for each type of spot and available spots total 3 queues
- Then check only the available queue for the type of vehicle and assign the spot from that queue and pop.
- When unparking, push the spot back to the respective queue.
that is O(1) for parking and unparking instead of O(n) to find the spot.

This can be scaled by letting the parkingLevel manage the queues for each type of spot and the parking lot just calls the parking level to get the spot for the vehicle and park it.

"""