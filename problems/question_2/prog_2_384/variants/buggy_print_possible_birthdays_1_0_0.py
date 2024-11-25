def unique_day(day, possible_birthdays):
    counter = 0
    for item in possible_birthdays:
        if item[1] == day:
            counter = counter + 1
    if counter != 1:
        return False
    return True


def unique_month(month, possible_birthdays):
    counter = 0
    for item in possible_birthdays:
        if item[0] == month:
            print(possible_birthdays)
            counter = counter + 1
    if counter != 1:
        return False
    return True


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 15, column 13: inserted print(possible_birthdays)
