"""
Meeting Scheduler
=================

Primary Requirements:
- Create rooms and track room availability.
- Schedule meetings for a valid time range.
- Reject overlapping meetings in the same room.
- Add participants to meetings.
- Cancel meetings and free the room.

Entities:
- MeetingRoom
- Meeting
- Calendar
- MeetingScheduler
"""

from datetime import datetime
import threading
import uuid


class MeetingRoom:
    def __init__(self, room_id: str, name: str, capacity: int):
        self.room_id = room_id
        self.name = name
        self.capacity = capacity


class Meeting:
    def __init__(
        self,
        meeting_id: str,
        room: MeetingRoom,
        organizer_id: str,
        participant_ids: set,
        start_time: datetime,
        end_time: datetime,
        title: str,
    ):
        self.meeting_id = meeting_id
        self.room = room
        self.organizer_id = organizer_id
        self.participant_ids = participant_ids
        self.start_time = start_time
        self.end_time = end_time
        self.title = title


class Calendar:
    def __init__(self):
        self.meetings = []
        self.lock = threading.RLock()

    def has_conflict(self, start_time: datetime, end_time: datetime) -> bool:
        with self.lock:
            return any(
                start_time < meeting.end_time and end_time > meeting.start_time
                for meeting in self.meetings
            )

    def add_meeting(self, meeting: Meeting):
        with self.lock:
            self.meetings.append(meeting)

    def remove_meeting(self, meeting_id: str):
        with self.lock:
            self.meetings[:] = [m for m in self.meetings if m.meeting_id != meeting_id]


class MeetingScheduler:
    def __init__(self):
        self.rooms = {}
        self.calendars = {}

    def add_room(self, room: MeetingRoom):
        self.rooms[room.room_id] = room
        self.calendars[room.room_id] = Calendar()

    def schedule_meeting(
        self,
        room_id: str,
        organizer_id: str,
        participant_ids: set,
        start_time: datetime,
        end_time: datetime,
        title: str,
    ) -> Meeting:
        if room_id not in self.rooms:
            raise ValueError("Room not found")
        if start_time >= end_time:
            raise ValueError("Start time must be before end time")

        calendar = self.calendars[room_id]
        if calendar.has_conflict(start_time, end_time):
            raise ValueError("Meeting time conflicts with another meeting")

        meeting = Meeting(
            str(uuid.uuid4()),
            self.rooms[room_id],
            organizer_id,
            set(participant_ids),
            start_time,
            end_time,
            title,
        )
        calendar.add_meeting(meeting)
        return meeting

    def cancel_meeting(self, room_id: str, meeting_id: str):
        if room_id not in self.calendars:
            raise ValueError("Room not found")
        self.calendars[room_id].remove_meeting(meeting_id)


if __name__ == "__main__":
    from datetime import timedelta

    scheduler = MeetingScheduler()
    scheduler.add_room(MeetingRoom("R1", "Conference Room", 10))

    meeting = scheduler.schedule_meeting(
        "R1",
        "U1",
        {"U1", "U2"},
        datetime.now(),
        datetime.now() + timedelta(hours=1),
        "Sprint Planning",
    )
    print(meeting.meeting_id, meeting.title)
