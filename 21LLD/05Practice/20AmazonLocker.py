"""
Amazon Locker
=============

Primary Requirements:
- Deliver a package to a locker near the requested location.
- Assign an available locker based on package size.
- Generate a pickup code for the customer.
- Allow the customer to collect the package using the code.
- Release the locker after successful pickup.
- Support package expiration and locker return cleanup.

Entities:
- Package: package ID, size, and recipient/customer ID.
- Locker: ID, size, availability, and deposited package.
- LockerSize: SMALL, MEDIUM, LARGE.
- LockerStatus: AVAILABLE, OCCUPIED.
- LockerReservation: package, locker, pickup code, and expiration time.
- LockerManager: assigns lockers, validates pickups, and returns packages.
"""

from enum import Enum
from datetime import datetime, timedelta
import secrets


class LockerSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3


class LockerStatus(Enum):
    AVAILABLE = "AVAILABLE"
    OCCUPIED = "OCCUPIED"


class Package:
    def __init__(self, package_id: str, recipient_id: str, size: LockerSize):
        self.package_id = package_id
        self.recipient_id = recipient_id
        self.size = size


class Locker:
    def __init__(self, locker_id: str, size: LockerSize):
        self.locker_id = locker_id
        self.size = size
        self.status = LockerStatus.AVAILABLE
        self.package = None

    def can_fit(self, package: Package) -> bool:
        return package.size.value <= self.size.value

    def deposit(self, package: Package):
        if self.status != LockerStatus.AVAILABLE:
            raise ValueError("Locker is not available")

        if not self.can_fit(package):
            raise ValueError("Package is too large for this locker")

        self.package = package
        self.status = LockerStatus.OCCUPIED

    def remove_package(self) -> Package:
        if self.status != LockerStatus.OCCUPIED or self.package is None:
            raise ValueError("Locker is empty")

        package = self.package
        self.package = None
        self.status = LockerStatus.AVAILABLE
        return package


class LockerReservation:
    def __init__(
        self,
        package: Package,
        locker: Locker,
        pickup_code: str,
        expires_at: datetime,
    ):
        self.package = package
        self.locker = locker
        self.pickup_code = pickup_code
        self.expires_at = expires_at

    def is_expired(self) -> bool:
        return datetime.now() >= self.expires_at


class LockerManager:
    def __init__(self):
        self.lockers = {}
        self.reservations = {}

    def add_locker(self, locker: Locker):
        if locker.locker_id in self.lockers:
            raise ValueError("Locker already exists")
        self.lockers[locker.locker_id] = locker

    def find_available_locker(self, package: Package) -> Locker:
        """Prefer the smallest locker that can hold the package."""
        candidates = [
            locker
            for locker in self.lockers.values()
            if locker.status == LockerStatus.AVAILABLE
            and locker.can_fit(package)
        ]

        if not candidates:
            raise ValueError("No suitable locker is available")

        return min(candidates, key=lambda locker: locker.size.value)

    def deposit_package(
        self,
        package: Package,
        pickup_code: str = None,
        valid_hours: int = 72,
    ) -> LockerReservation:
        locker = self.find_available_locker(package)
        locker.deposit(package)

        if pickup_code is None:
            pickup_code = secrets.token_hex(3).upper()

        reservation = LockerReservation(
            package=package,
            locker=locker,
            pickup_code=pickup_code,
            expires_at=datetime.now() + timedelta(hours=valid_hours),
        )
        self.reservations[package.package_id] = reservation
        return reservation

    def pickup_package(self, package_id: str, recipient_id: str, pickup_code: str) -> Package:
        reservation = self.reservations.get(package_id)

        if reservation is None:
            raise ValueError("Reservation not found")

        if reservation.is_expired():
            raise ValueError("Pickup code has expired")

        if reservation.package.recipient_id != recipient_id:
            raise ValueError("This package belongs to another recipient")

        if reservation.pickup_code != pickup_code:
            raise ValueError("Invalid pickup code")

        package = reservation.locker.remove_package()
        del self.reservations[package_id]
        return package

    def return_expired_package(self, package_id: str) -> Package:
        reservation = self.reservations.get(package_id)

        if reservation is None:
            raise ValueError("Reservation not found")

        if not reservation.is_expired():
            raise ValueError("Package has not expired yet")

        package = reservation.locker.remove_package()
        del self.reservations[package_id]
        return package


if __name__ == "__main__":
    manager = LockerManager()

    manager.add_locker(Locker("S1", LockerSize.SMALL))
    manager.add_locker(Locker("M1", LockerSize.MEDIUM))
    manager.add_locker(Locker("L1", LockerSize.LARGE))

    package = Package("PKG-001", "user-1", LockerSize.MEDIUM)
    reservation = manager.deposit_package(package, pickup_code="123456")

    print(f"Locker: {reservation.locker.locker_id}")
    print(f"Pickup code: {reservation.pickup_code}")

    collected = manager.pickup_package("PKG-001", "user-1", "123456")
    print(f"Collected: {collected.package_id}")
