"""
simulation.py - Jezgro sekvencijalne simulacije
"""

import random
from entities import Guest, Activity, Room


class EventSimulation:
    """
    Sekvencijalna simulacija planiranja događaja.
    Svaka iteracija = jedan vremenski korak događaja.
    """

    def __init__(self, guests: list, activities: list, rooms: list):
        self.guests = guests
        self.activities = activities
        self.rooms = rooms
        self.iteration = 0
        self.history = []

        # Mapa naziv -> Activity objekat za brži pristup
        self.activity_map = {a.name: a for a in activities}

        # Dodeli sobe aktivnostima po redosledu i napravi mapu aktivnost->soba
        self.activity_room_map = {}
        for i, activity in enumerate(activities):
            if i < len(rooms):
                rooms[i].assigned_activity = activity.name
                self.activity_room_map[activity.name] = rooms[i]

    def _reset_iteration(self):
        """Resetuje stanje pre svake iteracije."""
        for activity in self.activities:
            activity.reset()
        for guest in self.guests:
            guest.current_activity = None

    def _assign_guests(self):
        """
        Dodeljuje goste aktivnostima:
        - Gost pokušava da se priključi preferiranoj aktivnosti
        - Ako je puna, bira sledeću dostupnu
        - Ako nema slobodnih mesta, gost ostaje nedodeljen
        """
        shuffled_guests = random.sample(self.guests, len(self.guests))

        for guest in shuffled_guests:
            assigned = False

            for pref in guest.preferred_activities:
                activity = self.activity_map.get(pref)
                if not activity:
                    continue

                # Determine effective capacity: min(activity.max_participants, room.capacity) if room assigned
                room = self.activity_room_map.get(pref)
                if room is not None:
                    capacity_limit = min(activity.max_participants, room.capacity)
                else:
                    capacity_limit = activity.max_participants

                if activity.guest_count < capacity_limit:
                    activity.add_guest(guest.guest_id)
                    guest.current_activity = pref
                    assigned = True
                    break

            if not assigned:
                for activity in self.activities:
                    room = self.activity_room_map.get(activity.name)
                    if room is not None:
                        capacity_limit = min(activity.max_participants, room.capacity)
                    else:
                        capacity_limit = activity.max_participants

                    if activity.guest_count < capacity_limit:
                        activity.add_guest(guest.guest_id)
                        guest.current_activity = activity.name
                        break

    def _update_rooms(self):
        """Ažurira popunjenost prostorija."""
        for room in self.rooms:
            if room.assigned_activity:
                activity = self.activity_map.get(room.assigned_activity)
                if activity:
                    room.update_occupancy(activity.guest_count)
            else:
                room.reset()

    def _capture_state(self):
        """Snima trenutno stanje sistema."""
        state = {
            "iteration": self.iteration,
            "activities": {},
            "rooms": {},
            "unassigned_guests": []
        }

        for activity in self.activities:
            state["activities"][activity.name] = {
                "guest_count": activity.guest_count,
                "max_participants": activity.max_participants,
                "guests": list(activity.current_guests)
            }

        for room in self.rooms:
            state["rooms"][room.name] = {
                "occupancy": room._current_guests,
                "capacity": room.capacity,
                "occupancy_percent": round(room.occupancy_percent, 1),
                "activity": room.assigned_activity
            }

        state["unassigned_guests"] = [
            g.guest_id for g in self.guests if g.current_activity is None
        ]

        return state

    def run_iteration(self):
        """Izvršava jednu iteraciju simulacije."""
        self.iteration += 1
        self._reset_iteration()
        self._assign_guests()
        self._update_rooms()
        state = self._capture_state()
        self.history.append(state)
        return state

    def run(self, num_iterations: int):
        """Pokreće simulaciju za zadati broj iteracija."""
        print(f"Pokretanje simulacije: {num_iterations} iteracija, "
              f"{len(self.guests)} gostiju, {len(self.activities)} aktivnosti\n")

        for _ in range(num_iterations):
            state = self.run_iteration()
            self._print_iteration_summary(state)

        print("Simulacija završena.")
        return self.history

    def _print_iteration_summary(self, state: dict):
        """Ispisuje kratak pregled iteracije u konzolu."""
        print(f"--- Iteracija {state['iteration']} ---")
        for name, data in state["activities"].items():
            print(f"  {name}: {data['guest_count']}/{data['max_participants']} gostiju")
        unassigned = len(state["unassigned_guests"])
        if unassigned:
            print(f"  Nedodeljeni gosti: {unassigned}")
        print()