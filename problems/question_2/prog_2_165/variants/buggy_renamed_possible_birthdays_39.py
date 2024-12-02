def count_dates(date, possible_birthdays):
    count = 0
    for i in possible_birthdays:
        if i[1] == date:
            count += 1
    return count


def unique_day(date, possible_birthdays):
    if count_dates(date, possible_birthdays) == 1:
        return True
    else:
        return False


def count_months(month, possible_birthdays):
    count = 0
    for i in possible_birthdays:
        if i[0] == month:
            count += 1
    return count


def unique_month(month, possible_birthdays):
    if count_months(month, possible_birthdays) == 1:
        return True
    else:
        return False


def days(month, possible_birthdays):
    days_in_month = ()
    for i in possible_birthdays:
        if i[0] == month:
            days_in_month += (i[1],)
    return days_in_month


def contains_unique_day(month, renamed_possible_birthdays):
    for x in range(len(days(month, renamed_possible_birthdays))):
        if unique_day(x, renamed_possible_birthdays):
            return True
        elif unique_day(
            days(month, renamed_possible_birthdays)[-1], renamed_possible_birthdays
        ):
            return False


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed possible_birthdays to renamed_possible_birthdays
