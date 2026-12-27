"""
Uber / Ride Booking
===================

Primary Requirements:
- Riders can request a ride.
- Drivers can be available or unavailable.
- Match a ride to a nearby available driver.
- Track ride states from requested to completed/cancelled.
- Calculate a simple fare based on distance.

Entities:
- Rider
- Driver
- Location
- Ride
- RideStatus
- RideService
"""

from enum import Enum
from datetime import datetime
import threading
import uuid


class RideStatus(Enum):
    REQUESTED = "REQUESTED"
    ASSIGNED = "ASSIGNED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class Location:
    def __init__(self, latitude: float, longitude: float):
        self.latitude = latitude
        self.longitude = longitude

    def distance_to(self, other: "Location") -> float:
        return ((self.latitude - other.latitude) ** 2 + (self.longitude - other.longitude) ** 2) ** 0.5


class Rider:
    def __init__(self, rider_id: str, name: str):
        self.rider_id = rider_id
        self.name = name


class Driver:
    def __init__(self, driver_id: str, name: str, location: Location):
        self.driver_id = driver_id
        self.name = name
        self.location = location
        self.available = True


class Ride:
    def __init__(
        self,
        ride_id: str,
        rider: Rider,
        pickup: Location,
        dropoff: Location,
    ):
        self.ride_id = ride_id
        self.rider = rider
        self.pickup = pickup
        self.dropoff = dropoff
        self.driver = None
        self.status = RideStatus.REQUESTED
        self.created_at = datetime.now()

    def calculate_fare(self) -> float:
        distance = self.pickup.distance_to(self.dropoff)
        return round(50 + distance * 20, 2)


class RideService:
    def __init__(self):
        self.drivers = {}
        self.rides = {}
        self.lock = threading.RLock()

    def add_driver(self, driver: Driver):
        self.drivers[driver.driver_id] = driver

    def request_ride(self, rider: Rider, pickup: Location, dropoff: Location) -> Ride:
        ride = Ride(str(uuid.uuid4()), rider, pickup, dropoff)

        with self.lock:
            available = [driver for driver in self.drivers.values() if driver.available]
            if not available:
                ride.status = RideStatus.CANCELLED
                self.rides[ride.ride_id] = ride
                return ride

            driver = min(
                available,
                key=lambda item: item.location.distance_to(pickup),
            )
            driver.available = False
            ride.driver = driver
            ride.status = RideStatus.ASSIGNED

        self.rides[ride.ride_id] = ride
        return ride

    def start_ride(self, ride_id: str):
        ride = self.rides.get(ride_id)
        if ride is None:
            raise ValueError("Ride not found")
        if ride.status != RideStatus.ASSIGNED:
            raise ValueError("Ride cannot be started")
        ride.status = RideStatus.IN_PROGRESS

    def complete_ride(self, ride_id: str):
        ride = self.rides.get(ride_id)
        if ride is None:
            raise ValueError("Ride not found")
        if ride.status != RideStatus.IN_PROGRESS:
            raise ValueError("Ride is not in progress")

        ride.status = RideStatus.COMPLETED
        ride.driver.available = True
        return ride.calculate_fare()

    def cancel_ride(self, ride_id: str):
        ride = self.rides.get(ride_id)
        if ride is None:
            raise ValueError("Ride not found")

        ride.status = RideStatus.CANCELLED
        if ride.driver is not None:
            ride.driver.available = True


if __name__ == "__main__":
    service = RideService()
    service.add_driver(Driver("D1", "Rahul", Location(10, 10)))
    service.add_driver(Driver("D2", "Neha", Location(12, 12)))

    rider = Rider("U1", "Alice")
    ride = service.request_ride(rider, Location(10, 10), Location(14, 14))
    print(ride.status.value, ride.driver.name if ride.driver else None)

    service.start_ride(ride.ride_id)
    print(service.complete_ride(ride.ride_id))
