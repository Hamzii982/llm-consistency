def unique_day(day, possible_birthdays):
    counter = 0
    for item in possible_birthdays:
        if item[1] == day:
            counter = counter + 1
    if counter != 1:
        return False
    return True


def unique_month(month, possible_birthdays):
    renamed_counter = 0
    for item in possible_birthdays:
        if item[0] == month:
            renamed_counter = renamed_counter + 1
    if renamed_counter != 1:
        return False
    return True


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed counter to renamed_counter
