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
- Movie, Theater, Screen, Show
- Seat, SeatStatus
- Booking
- MovieTicketService
"""

from enum import Enum
from datetime import datetime
from threading import RLock
import uuid


class SeatStatus(Enum):
    AVAILABLE = "AVAILABLE"
    LOCKED = "LOCKED"
    BOOKED = "BOOKED"


class Seat:
    def __init__(self, seat_id: str, row: str, number: int):
        self.seat_id = seat_id
        self.row = row
        self.number = number
        self.status = SeatStatus.AVAILABLE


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

    def add_seats(self, count: int):
        for number in range(1, count + 1):
            seat_id = f"{self.screen_id}-A-{number}"
            self.seats[seat_id] = Seat(seat_id, "A", number)

    def get_available_seats(self):
        return [seat for seat in self.seats.values() if seat.status == SeatStatus.AVAILABLE]


class Booking:
    def __init__(self, booking_id: str, user_id: str, show: Show, seats: list):
        self.booking_id = booking_id
        self.user_id = user_id
        self.show = show
        self.seats = seats
        self.created_at = datetime.now()


class MovieTicketService:
    def __init__(self):
        self.movies = {}
        self.theaters = {}
        self.shows = {}
        self.bookings = {}
        self.lock = RLock()

    def add_movie(self, movie: Movie):
        self.movies[movie.movie_id] = movie

    def add_theater(self, theater: Theater):
        self.theaters[theater.theater_id] = theater

    def add_show(self, show: Show):
        self.shows[show.show_id] = show

    def book_seats(self, show_id: str, user_id: str, seat_ids: list) -> Booking:
        with self.lock:
            show = self.shows.get(show_id)
            if show is None:
                raise ValueError("Show not found")

            selected = []
            for seat_id in seat_ids:
                seat = show.seats.get(seat_id)
                if seat is None:
                    raise ValueError(f"Unknown seat: {seat_id}")
                if seat.status != SeatStatus.AVAILABLE:
                    raise ValueError(f"Seat is unavailable: {seat_id}")
                selected.append(seat)

            # Lock all requested seats atomically, then confirm the booking.
            for seat in selected:
                seat.status = SeatStatus.BOOKED

            booking = Booking(str(uuid.uuid4()), user_id, show, selected)
            self.bookings[booking.booking_id] = booking
            return booking


if __name__ == "__main__":
    service = MovieTicketService()
    movie = Movie("M1", "Interstellar", 169)
    service.add_movie(movie)

    show = Show("S1", movie, "SCREEN-1", datetime.now())
    show.add_seats(5)
    service.add_show(show)

    booking = service.book_seats("S1", "USER-1", ["SCREEN-1-A-1", "SCREEN-1-A-2"])
    print(booking.booking_id, [seat.seat_id for seat in booking.seats])
