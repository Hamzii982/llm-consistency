def unique_day(renamed_date, possible_birthdays):
    count = 0
    for i in possible_birthdays:
        if renamed_date == i[1]:
            count += 1
    return count
    if count == 1:
        return True
    return False


def unique_month(month, possible_birthdays):
    return


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed date to renamed_date
