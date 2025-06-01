from datetime import date, datetime
from typing import NamedTuple

import pytz
from tzfpy import get_tz

import kosmorrolib
from kosmorrolib import Position, Event, MoonPhaseType, ObjectIdentifier
from kosmorrolib.model import AsterEphemerides

from celestial_trip_planner.date_utils import days_between_dates, Period


class TripStage(NamedTuple):
    name: str
    period: Period
    position: Position


class TripStageEvents(NamedTuple):
    stage: TripStage
    events: list[Event]
    moon_phases: dict[MoonPhaseType, Period]
    ephemeris: dict[date, dict[ObjectIdentifier, AsterEphemerides]]


Trip = list[TripStage]
TripEvents = list[TripStageEvents]


def get_trip_events(trip: Trip) -> TripEvents:
    """
    Generates a comprehensive list of events and celestial data for each stage of a trip.
    This function processes every stage within the given trip and computes the associated
    events, moon phases, and ephemeris data based on the location and time associated with
    each stage.

    All dates in the output are expressed in the local timezone of the trip’ stage’s position.

    :param trip: A list of trip stages containing the “when” and the “where”.
    :return: A list of calculated events, moon phases, and ephemeris data for each stage
        of the provided trip.
    """
    events: TripEvents = []

    for stage in trip:
        stage_tz_name = get_tz(stage.position.longitude, stage.position.latitude)

        stage_events = []
        stage_moon_phases = dict()
        stage_ephemeris = dict()

        for day in stage.period.get_days():
            stage_tz = pytz.timezone(stage_tz_name)
            stage_day_tz_offset = stage_tz.utcoffset(
                datetime(day.year, day.month, day.day)
            )
            stage_day_tz_offset_hours = stage_day_tz_offset.seconds / 3600

            stage_events += kosmorrolib.get_events(
                day, timezone=stage_day_tz_offset_hours
            )

            moon_phase = kosmorrolib.get_moon_phase(
                day, timezone=stage_day_tz_offset_hours
            )

            if moon_phase.phase_type not in stage_moon_phases:
                stage_moon_phases[moon_phase.phase_type] = Period(
                    begin=moon_phase.time or day, end=moon_phase.next_phase_date or day
                )
            else:
                previous_period = stage_moon_phases[moon_phase.phase_type]
                stage_moon_phases[moon_phase.phase_type] = Period(
                    begin=previous_period.begin, end=moon_phase.time or day
                )

            stage_ephemeris[day] = dict()
            for ephemeris in kosmorrolib.get_ephemerides(
                stage.position, day, timezone=stage_day_tz_offset_hours
            ):
                stage_ephemeris[day][ephemeris.object.identifier] = ephemeris

        events.append(
            TripStageEvents(
                stage=stage,
                events=stage_events,
                moon_phases=stage_moon_phases,
                ephemeris=stage_ephemeris,
            )
        )

    return events
