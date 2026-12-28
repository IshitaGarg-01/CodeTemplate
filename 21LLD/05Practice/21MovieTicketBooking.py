"""
Movie Ticket Booking
====================

Primary Requirements:
- Show movies in screens and theaters.
- Let users choose a show and available seats.
- Lock seats briefly before payment.
- Confirm a booking only for locked seats.
- Prevent concurrent or duplicate bookings.

Entities:
- Movie, Theater, Show
- Seat, SeatStatus
- Booking
- MovieTicketService
"""

from enum import Enum
from datetime import datetime, timedelta
from abc import ABC, abstractmethod
from threading import RLock
import uuid


class SeatStatus(Enum):
    AVAILABLE = "AVAILABLE"
    LOCKED = "LOCKED"
    BOOKED = "BOOKED"


class SeatType(Enum):
    NORMAL = ("NORMAL", 250)
    PREMIUM = ("PREMIUM", 400)
    RECLINER = ("RECLINER", 600)


class Seat:
    def __init__(self, seat_id: str, row: str, number: int, seat_type: SeatType):
        self.seat_id = seat_id
        self.row = row
        self.number = number
        self.seat_type = seat_type
        self.status = SeatStatus.AVAILABLE
        self.locked_by = None
        self.locked_until = None

    def price(self):
        return self.seat_type.value[1]


class SeatLock:
    # A SeatLock represents one user's temporary reservation for multiple seats.
    # It identifies ownership, the exact seats, and the common expiry time.
    def __init__(self, user_id: str, seat_ids: list, expires_at: datetime):
        self.user_id = user_id
        self.seat_ids = seat_ids
        self.expires_at = expires_at


class BookingStatus(Enum):
    PENDING_PAYMENT = "PENDING_PAYMENT"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"


class PaymentStatus(Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> PaymentStatus:
        pass


class CardPayment(PaymentStrategy):
    def __init__(self, success: bool = True):
        self.success = success

    def pay(self, amount: float) -> PaymentStatus:
        return PaymentStatus.SUCCESS if self.success else PaymentStatus.FAILED


class Movie:
    def __init__(self, movie_id: str, title: str, duration_minutes: int):
        self.movie_id = movie_id
        self.title = title
        self.duration_minutes = duration_minutes


class Theater:
    def __init__(self, theater_id: str, name: str):
        self.theater_id = theater_id
        self.name = name


class Show:
    def __init__(self, show_id: str, movie: Movie, screen_id: str, start_time: datetime):
        self.show_id = show_id
        self.movie = movie
        self.screen_id = screen_id
        self.start_time = start_time
        self.seats = {}

    def add_seats(
        self,
        count: int,
        seat_type: SeatType = SeatType.NORMAL,
        row: str = "A",
    ):
        for number in range(1, count + 1):
            seat_id = f"{self.screen_id}-{row}-{number}"
            self.seats[seat_id] = Seat(seat_id, row, number, seat_type)

    def get_available_seats(self):
        return [seat for seat in self.seats.values() if seat.status == SeatStatus.AVAILABLE]


class Booking:
    def __init__(
        self,
        booking_id: str,
        user_id: str,
        show: "Show",
        seats: list,
        amount: float,
    ):
        self.booking_id = booking_id
        self.user_id = user_id
        self.show = show
        self.seats = seats
        self.amount = amount
        self.status = BookingStatus.PENDING_PAYMENT
        self.payment_status = PaymentStatus.PENDING
        self.created_at = datetime.now()


class MovieTicketService:
    def __init__(self):
        self.movies = {}
        self.theaters = {}
        self.shows = {}
        self.bookings = {}
        # RLock (reentrant lock) allows the same thread to acquire this lock again
        # without deadlocking. It protects seat selection and booking atomically.
        # A normal Lock would also work here because this code does not reacquire it.
        self.lock = RLock()

    def add_movie(self, movie: Movie):
        self.movies[movie.movie_id] = movie

    def add_theater(self, theater: Theater):
        self.theaters[theater.theater_id] = theater

    def add_show(self, show: Show):
        self.shows[show.show_id] = show

    def lock_seats(
        self,
        show_id: str,
        user_id: str,
        seat_ids: list,
        lock_seconds: int = 300,
    ) -> SeatLock:
        with self.lock:
            show = self.shows.get(show_id)
            if show is None:
                raise ValueError("Show not found")
            if not seat_ids:
                raise ValueError("At least one seat is required")

            self.release_expired_locks(show_id)
            selected = []

            for seat_id in seat_ids:
                seat = show.seats.get(seat_id)
                if seat is None:
                    raise ValueError(f"Unknown seat: {seat_id}")
                if seat.status != SeatStatus.AVAILABLE:
                    raise ValueError(f"Seat is unavailable: {seat_id}")
                selected.append(seat)

            expires_at = datetime.now() + timedelta(seconds=lock_seconds)
            for seat in selected:
                seat.status = SeatStatus.LOCKED
                seat.locked_by = user_id
                seat.locked_until = expires_at

            return SeatLock(user_id, [seat.seat_id for seat in selected], expires_at)

    def release_expired_locks(self, show_id: str):
        show = self.shows.get(show_id)
        if show is None:
            return

        now = datetime.now()
        with self.lock:
            for seat in show.seats.values():
                if (
                    seat.status == SeatStatus.LOCKED
                    and seat.locked_until is not None
                    and now >= seat.locked_until
                ):
                    seat.status = SeatStatus.AVAILABLE
                    seat.locked_by = None
                    seat.locked_until = None

    def pay_and_confirm(
        self,
        show_id: str,
        user_id: str,
        seat_lock: SeatLock,
        payment_strategy: PaymentStrategy,
    ) -> Booking:
        with self.lock:
            show = self.shows.get(show_id)
            if show is None:
                raise ValueError("Show not found")

            if datetime.now() >= seat_lock.expires_at:
                self.release_expired_locks(show_id)
                raise ValueError("Seat lock has expired")

            seats = []
            for seat_id in seat_lock.seat_ids:
                seat = show.seats.get(seat_id)
                if (
                    seat is None
                    or seat.status != SeatStatus.LOCKED
                    or seat.locked_by != user_id
                ):
                    raise ValueError(f"Seat is not locked by this user: {seat_id}")
                seats.append(seat)

            amount = sum(seat.price() for seat in seats)
            payment_status = payment_strategy.pay(amount)

            booking = Booking(
                str(uuid.uuid4()),
                user_id,
                show,
                seats,
                amount,
            )
            booking.payment_status = payment_status

            if payment_status != PaymentStatus.SUCCESS:
                booking.status = BookingStatus.CANCELLED
                for seat in seats:
                    seat.status = SeatStatus.AVAILABLE
                    seat.locked_by = None
                    seat.locked_until = None
                return booking

            booking.status = BookingStatus.CONFIRMED
            for seat in seats:
                seat.status = SeatStatus.BOOKED
                seat.locked_by = None
                seat.locked_until = None

            self.bookings[booking.booking_id] = booking
            return booking

    def cancel_booking(self, booking_id: str) -> bool:
        with self.lock:
            booking = self.bookings.get(booking_id)
            if booking is None:
                return False

            booking.status = BookingStatus.CANCELLED
            for seat in booking.seats:
                if seat.status == SeatStatus.BOOKED:
                    seat.status = SeatStatus.AVAILABLE
                    seat.locked_by = None
                    seat.locked_until = None
            return True

    def book_tickets(
        self,
        show_id: str,
        user_id: str,
        seat_ids: list,
        payment_strategy: PaymentStrategy,
        lock_seconds: int = 300,
    ) -> Booking:
        seat_lock = self.lock_seats(
            show_id,
            user_id,
            seat_ids,
            lock_seconds,
        )

        return self.pay_and_confirm(
            show_id,
            user_id,
            seat_lock,
            payment_strategy,
        )


if __name__ == "__main__":
    service = MovieTicketService()
    movie = Movie("M1", "Interstellar", 169)
    service.add_movie(movie)

    show = Show("S1", movie, "SCREEN-1", datetime.now())
    show.add_seats(3, SeatType.NORMAL, "A")
    show.add_seats(2, SeatType.PREMIUM, "B")
    show.add_seats(1, SeatType.RECLINER, "C")
    service.add_show(show)

    booking = service.book_tickets(
        "S1",
        "USER-1",
        ["SCREEN-1-A-1", "SCREEN-1-B-1", "SCREEN-1-C-1"],
        CardPayment(success=True),
    )
    print("Booking confirmed:", booking.booking_id, "Amount:", booking.amount)

    print("Cancelled:", service.cancel_booking(booking.booking_id))
