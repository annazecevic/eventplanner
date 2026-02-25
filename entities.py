"""
entities.py - Definicija entiteta simulacije
"""


class Guest:
    """Predstavlja gosta na događaju."""

    def __init__(self, guest_id: int, preferred_activities: list):
        self.guest_id = guest_id
        self.preferred_activities = preferred_activities
        self.current_activity = None

    def __repr__(self):
        return f"Guest(id={self.guest_id}, preferences={self.preferred_activities}, current={self.current_activity})"


class Activity:
    """Predstavlja aktivnost na događaju."""

    def __init__(self, name: str, max_participants: int):
        self.name = name
        self.max_participants = max_participants
        self.current_guests = []

    @property
    def is_full(self):
        return len(self.current_guests) >= self.max_participants

    @property
    def guest_count(self):
        return len(self.current_guests)

    def add_guest(self, guest_id: int):
        if not self.is_full:
            self.current_guests.append(guest_id)
            return True
        return False

    def remove_guest(self, guest_id: int):
        if guest_id in self.current_guests:
            self.current_guests.remove(guest_id)

    def reset(self):
        self.current_guests.clear()

    def __repr__(self):
        return f"Activity(name={self.name}, guests={self.guest_count}/{self.max_participants})"


class Room:
    """Predstavlja prostoriju na događaju."""

    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.assigned_activity = None
        self._current_guests = 0

    @property
    def occupancy_percent(self):
        if self.capacity == 0:
            return 0.0
        return (self._current_guests / self.capacity) * 100

    def update_occupancy(self, guest_count: int):
        self._current_guests = guest_count

    def reset(self):
        self._current_guests = 0

    def __repr__(self):
        return f"Room(name={self.name}, occupancy={self._current_guests}/{self.capacity})"