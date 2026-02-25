"""
main.py - Ulazna tačka simulacije
Pokretanje: python main.py
"""

import random
from entities import Guest, Activity, Room
from simulation import EventSimulation
from output import save_text_report, save_json_report, save_csv_report


def setup_event():
    """
    Konfiguriše entitete za simulaciju.
    Ovde možeš menjati broj gostiju, aktivnosti i prostorije.
    """

    # ---- AKTIVNOSTI ----
    activities = [
        Activity("Modna revija",      max_participants=10),
        Activity("Foto kutak",        max_participants=6),
        Activity("Koktel bar",        max_participants=8),
        Activity("DJ podijum",        max_participants=15),
        Activity("Ukrasna radionica", max_participants=5),
    ]

    # ---- PROSTORIJE ----
    rooms = [
        Room("Velika sala",   capacity=20),
        Room("Foto studio",   capacity=8),
        Room("Bar sala",      capacity=12),
        Room("Dens floor",    capacity=25),
        Room("Radna soba",    capacity=7),
    ]

    # ---- GOSTI ----
    activity_names = [a.name for a in activities]
    guests = []

    random.seed(42)

    for i in range(1, 31):  # 30 gostiju
        num_prefs = random.randint(2, 3)
        preferences = random.sample(activity_names, num_prefs)
        guests.append(Guest(guest_id=i, preferred_activities=preferences))

    return guests, activities, rooms


def main():
    print("=" * 60)
    print("   VIRTUAL EVENT PLANNER - SEKVENCIJALNA SIMULACIJA")
    print("=" * 60 + "\n")

    guests, activities, rooms = setup_event()

    sim = EventSimulation(guests, activities, rooms)
    history = sim.run(num_iterations=10)

    print("\nGenerisanje izlaznih fajlova...")
    save_text_report(history)
    save_json_report(history)
    save_csv_report(history)

    print("\nSvi fajlovi su sačuvani u folderu 'output/'.")


if __name__ == "__main__":
    main()