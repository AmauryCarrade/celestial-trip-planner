from kosmorrolib import ObjectIdentifier
from rich.console import Console
from datetime import date

from celestial_trip_planner import TripStage, Period, Position
from celestial_trip_planner.display import display_trip_events

TRIP = [
    TripStage(
        "Genève",
        Period(date(2025, 6, 2), date(2025, 6, 4)),
        Position(46.2278024306066, 6.13725477657113),
    ),
    TripStage(
        "Lucerne",
        Period(date(2025, 6, 5), date(2025, 6, 8)),
        Position(47.051991429817534, 8.298995485006714),
    ),
    TripStage(
        "Vaduz",
        Period(date(2025, 6, 9), date(2025, 6, 9)),
        Position(47.14084654959819, 9.524793183402942),
    ),
    TripStage(
        "Vienne",
        Period(date(2025, 6, 10), date(2025, 6, 20)),
        Position(48.20661282562543, 16.38097963065723),
    ),
    TripStage(
        "Bratislava",
        Period(date(2025, 6, 21), date(2025, 6, 22)),
        Position(48.14045023231029, 17.108355759227926),
    ),
    TripStage(
        "Kiev",
        Period(date(2025, 6, 24), date(2025, 6, 25)),
        Position(50.436863161750374, 30.556507678740555),
    ),
    TripStage(
        "Kânyâkumârî",
        Period(date(2025, 6, 28), date(2025, 7, 2)),
        Position(8.084864698636927, 77.54787620415749),
    ),
]

EPHEMERIS_OBJECTS_TO_SHOW = (
    ObjectIdentifier.SUN,
    ObjectIdentifier.MOON,
    ObjectIdentifier.MARS,
    ObjectIdentifier.JUPITER,
    ObjectIdentifier.SATURN,
    ObjectIdentifier.PLUTO,
)

console = Console(highlight=False)

display_trip_events(
    TRIP,
    ephemeris_objects_to_show=EPHEMERIS_OBJECTS_TO_SHOW,
    console=console,
    display_loading=True,
)
