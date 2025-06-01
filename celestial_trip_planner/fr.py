from collections.abc import Callable
from datetime import datetime

from kosmorrolib import MoonPhaseType, EventType, Event, ObjectIdentifier, SeasonType

MOON_PHASES_NAMES: dict[MoonPhaseType, str] = {
    MoonPhaseType.NEW_MOON: "Nouvelle Lune",
    MoonPhaseType.WAXING_CRESCENT: "Premier Croissant",
    MoonPhaseType.FIRST_QUARTER: "Premier Quartier",
    MoonPhaseType.WAXING_GIBBOUS: "Gibbeuse Croissante",
    MoonPhaseType.FULL_MOON: "Pleine Lune",
    MoonPhaseType.WANING_GIBBOUS: "Gibbeuse Décroissante",
    MoonPhaseType.LAST_QUARTER: "Dernier Quartier",
    MoonPhaseType.WANING_CRESCENT: "Dernier Croissant",
}

MOON_PHASES_EMOJIS: dict[MoonPhaseType, str] = {
    MoonPhaseType.NEW_MOON: "new_moon",
    MoonPhaseType.WAXING_CRESCENT: "waxing_crescent_moon",
    MoonPhaseType.FIRST_QUARTER: "first_quarter_moon",
    MoonPhaseType.WAXING_GIBBOUS: "waxing_gibbous_moon",
    MoonPhaseType.FULL_MOON: "full_moon",
    MoonPhaseType.WANING_GIBBOUS: "waning_gibbous_moon",
    MoonPhaseType.LAST_QUARTER: "last_quarter_moon",
    MoonPhaseType.WANING_CRESCENT: "waning_crescent_moon",
}

NEW_SEASON_NAMES: dict[SeasonType, str] = {
    SeasonType.MARCH_EQUINOX: "printemps",
    SeasonType.JUNE_SOLSTICE: "été",
    SeasonType.SEPTEMBER_EQUINOX: "automne",
    SeasonType.DECEMBER_SOLSTICE: "hiver",
}

EVENT_NAMES: dict[EventType, tuple[str, Callable[[Event], str] | None]] = {
    EventType.OPPOSITION: ("%s est en opposition", None),
    EventType.CONJUNCTION: ("%s et %s sont en conjonction", None),
    EventType.OCCULTATION: ("%s éclipse %s", None),
    EventType.MAXIMAL_ELONGATION: (
        "L’élongation de %s est maximale",
        lambda e: "{:.3n}°".format(e.details["deg"]),
    ),
    EventType.PERIGEE: ("%s est à son périastre", None),
    EventType.APOGEE: ("%s est à son apogée", None),
    EventType.SEASON_CHANGE: (
        "Changement de saison",
        lambda e: NEW_SEASON_NAMES[e.details["season"]],
    ),
}

OBJECTS_NAMES = {
    ObjectIdentifier.SUN: "le Soleil",
    ObjectIdentifier.MOON: "la Lune",
    ObjectIdentifier.MERCURY: "Mercure",
    ObjectIdentifier.VENUS: "Vénus",
    ObjectIdentifier.EARTH: "la Terre",
    ObjectIdentifier.MARS: "Mars",
    ObjectIdentifier.JUPITER: "Jupiter",
    ObjectIdentifier.SATURN: "Saturne",
    ObjectIdentifier.URANUS: "Uranus",
    ObjectIdentifier.NEPTUNE: "Neptune",
    ObjectIdentifier.PLUTO: "Pluton",
}


def from_event(event: Event, with_description: bool = True) -> None | str:
    string, details = EVENT_NAMES.get(event.event_type, (None, None))

    if string is None:
        return None

    string = string % tuple([from_object(o.identifier) for o in event.objects])

    if details is not None and with_description:
        return "%s (%s)" % (string, details(event))

    return string


def from_moon_phase(moon_phase: MoonPhaseType, emoji=False) -> None | str:
    return (MOON_PHASES_EMOJIS if emoji else MOON_PHASES_NAMES).get(moon_phase)


def from_object(identifier: ObjectIdentifier) -> str:
    return OBJECTS_NAMES.get(identifier)


def from_time_interval(begin_time: datetime | None, end_time: datetime | None) -> str:
    _format = "%H:%M"
    if begin_time is None and end_time is None:
        return ""
    if begin_time is None:
        return f"→ {end_time.strftime(_format)}"
    if end_time is None:
        return f"{begin_time.strftime(_format)} →"

    return f"{begin_time.strftime(_format)} → {end_time.strftime(_format)}"


def capfirst(s: str) -> str:
    """
    Capitalizes the first character of the input string without changing anything else.

    :param s: The input string to be modified.
    :return: A string with the first character capitalized.
    """
    return s[0].upper() + s[1:]
