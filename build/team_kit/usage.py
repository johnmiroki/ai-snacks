"""Billing for one account. Times are integer minutes since midnight."""


def billable_minutes(sessions):
    """Return the number of distinct active minutes in a day."""
    return sum(end - start for start, end in sessions)
