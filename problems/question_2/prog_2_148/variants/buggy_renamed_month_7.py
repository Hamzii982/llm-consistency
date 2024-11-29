def unique_day(day, possible_birthdays):
    count = 0
    for birthday in possible_birthdays:
        if day == birthday[1]:
            count += 1
        if count > 1:
            return False
    return True


def unique_month(renamed_month, possible_birthdays):
    count = 0
    for birthday in possible_birthdays:
        if renamed_month == birthday[1]:
            count += 1
        if count > 1:
            return False
    return True


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed month to renamed_month
