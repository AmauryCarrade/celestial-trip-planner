from typing import List

from kosmorrolib import ObjectIdentifier
from rich.console import Console
from rich.table import Table

from celestial_trip_planner import get_trip_events, Period, Trip
from celestial_trip_planner.fr import (
    from_moon_phase,
    capfirst,
    from_event,
    from_object,
    from_time_interval,
)


def display_trip_events(
    trip_stages: Trip,
    ephemeris_objects_to_show: tuple[ObjectIdentifier, ...] = None,
    console: Console = None,
    display_loading: bool = True,
):
    """
    Computes, then displays, trip events with detailed stages, including moon phases,
    astronomical events, and ephemeris data, on the console. Optionally, a loading
    status can be shown while fetching the trip events.

    This method displays directly astronomical events and ephemeris data on the console
    in a human-readable format. If you want the raw underlying data, use the `get_trip_events`
    method instead.

    :param trip_stages: A list of `TripStage` instances that represent the various
                        stages of the trip.
    :param ephemeris_objects_to_show: A tuple of `ObjectIdentifier` indicating
                                      the celestial objects whose ephemeris data
                                      should be displayed. Defaults to `(SUN, MOON)`.
    :param console: An instance of `Console` used for printing outputs. If not provided,
                    a new one will be created with sensible defaults.
    :param display_loading: A boolean flag determining whether a loading status should
                            be displayed while processing the trip stages. Defaults to `True`.
    :return: None
    """
    if console is None:
        console = Console(highlight=False)

    if ephemeris_objects_to_show is None:
        ephemeris_objects_to_show = (ObjectIdentifier.SUN, ObjectIdentifier.MOON)

    if display_loading:
        with console.status("Calcul…", spinner="moon"):
            trip_stages = get_trip_events(trip_stages)
    else:
        trip_stages = get_trip_events(trip_stages)

    for stage in trip_stages:
        console.rule(f"[bold red]{stage.stage.name}")

        if stage.moon_phases:
            print()
            console.print("[b blue]Phases de la Lune")

            for phase, period in stage.moon_phases.items():
                console.print(
                    f":{from_moon_phase(phase, emoji=True)}: [dim]{period}[/] {from_moon_phase(phase)}"
                )

        if stage.events:
            print()
            console.print("[b blue]Événements astronomiques")

            for event in stage.events:
                period = Period(event.start_time, event.end_time)
                console.print(
                    f"– [dim]{period}[/] {capfirst(from_event(event, with_description=True))}"
                )

        if stage.ephemeris:
            print()
            console.print("[b blue]Éphémérides")

            table = Table(show_lines=True)

            table.add_column("", style="dim")
            for object_id in ephemeris_objects_to_show:
                table.add_column(capfirst(from_object(object_id)))

            for ephemeris_date, ephemeris in stage.ephemeris.items():
                table.add_row(
                    ephemeris_date.strftime("%d/%m/%Y"),
                    *map(
                        lambda object_id: from_time_interval(
                            ephemeris[object_id].rise_time,
                            ephemeris[object_id].set_time,
                        ),
                        ephemeris_objects_to_show,
                    ),
                )

            console.print(table)

        print()
