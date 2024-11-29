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
            print(possible_birthdays)
            counter = counter + 1
    if counter > 1:
        return False
    else:
        return True


def contains_unique_day(month, possible_birthdays):
    x = ()
    for i in possible_birthdays:
        if i[0] == month:
            x = x + (i,)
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
# Line 16, column 13: inserted print(possible_birthdays)
