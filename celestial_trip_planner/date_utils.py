from datetime import date, timedelta, datetime
from typing import NamedTuple


def days_between_dates(begin: date, end: date, inclusive: bool = True) -> list[date]:
    """
    Calculates the list of dates between two given dates.

    This function generates all dates in the range between the `begin` and `end`
    dates, inclusive of both ends if the `inclusive` parameter is set to `True`.

    :param begin: Start date of the range.
    :param end: End date of the range.
    :param inclusive: Whether to include the `end` date in the output range
        (default is True).
    :return: List of dates between `begin` and `end`, optionally inclusive of
        the end date.
    """
    return [
        begin + timedelta(days=x)
        for x in range((end - begin).days + (1 if inclusive else 0))
    ]


class Period(NamedTuple):
    begin: date | datetime
    end: date | datetime | None

    @property
    def begin_date(self):
        return self.begin if type(self.begin) is date else self.begin.date()

    @property
    def end_date(self):
        return (
            self.end if self.end is None or type(self.end) is date else self.end.date()
        )

    def get_days(self) -> list[date]:
        """
        Gets a list of dates in the period, inclusive.

        :return: A list of days represented as `datetime.date` objects
            that span from the start to the end dates (inclusive); or
            just the start date if the period is not ending.
        :rtype: list[datetime.date]
        """
        if self.end is None:
            return [self.begin]

        return days_between_dates(self.begin_date, self.end_date)

    def __str__(self):
        if self.end is None or (self.end_date - self.begin_date).days < 1:
            return str(self.begin.strftime("%d/%m/%Y"))
        else:
            return (
                f"{self.begin.strftime('%d/%m/%Y')} → {self.end.strftime('%d/%m/%Y')}"
            )
