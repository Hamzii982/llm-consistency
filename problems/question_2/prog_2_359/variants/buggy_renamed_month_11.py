def unique_day(day, possible_birthdays):
    bag = ()
    for date in possible_birthdays:
        if date[1] == day:
            bag += (date[1],)
    if len(bag) >= 2:
        return False
    return True


def unique_month(renamed_month, possible_birthdays):
    bag = ()
    for date in possible_birthdays:
        if date[0] == renamed_month:
            bag += (date[0],)
    if len(bag) >= 2:
        return False
    return True


def contains_unique_day(month, possible_birthdays):
    for date in possible_birthdays:
        if date[0] == month:
            day = date[1]
            if unique_day(day, possible_birthdays):
                return True
            else:
                continue
    return False


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed month to renamed_month
