def unique_day(day, possible_birthdays):
    counter = 0
    for i in possible_birthdays:
        if i[1] == day:
            counter = counter + 1
    if counter > 1:
        return False
    else:
        return True


def unique_month(month, possible_birthdays):
    counter = 0
    for i in possible_birthdays:
        if i[0] == month:
            counter = counter + 1
    if counter > 1:
        return False
    else:
        return True


def contains_unique_day(month, possible_birthdays):
    x = ()
    for renamed_i in possible_birthdays:
        if renamed_i[0] == month:
            x = x + (renamed_i,)
    total = 0
    for i in x:
        total = total + unique_day(i[1], possible_birthdays)
    if total != 0:
        return True
    else:
        return False


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
