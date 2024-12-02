def unique_day(date, possible_birthdays):
    count = 0
    for i in possible_birthdays:
        if i[1] == date:
            count += 1
    return count == 1


def unique_month(month, possible_birthdays):
    for i in possible_birthdays:
        if i[0] == month:
            count += 1
    return count == 1


def contains_unique_day(month, renamed_possible_birthdays):
    for i in renamed_possible_birthdays:
        if i[0] == month:
            tf = tf or unique_day(i[1], renamed_possible_birthdays)
    return tf


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed possible_birthdays to renamed_possible_birthdays
