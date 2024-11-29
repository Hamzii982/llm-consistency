def unique_day(day, possible_birthdays):
    counter = 0
    for item in possible_birthdays:
        if item[1] == day:
            counter = counter + 1
    if counter != 1:
        return False
    return True


def unique_month(renamed_month, possible_birthdays):
    counter = 0
    for item in possible_birthdays:
        if item[0] == renamed_month:
            counter = counter + 1
    if counter != 1:
        return False
    return True


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed month to renamed_month
