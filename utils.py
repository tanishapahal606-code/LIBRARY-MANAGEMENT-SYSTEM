def calculate_fine(days):
    fine = 0
    rate = 10

    week = 1
    remaining_days = days

    while remaining_days > 0:
        days_in_week = min(7, remaining_days)
        fine += days_in_week * (rate * week)
        remaining_days -= 7
        week += 1

    return fine