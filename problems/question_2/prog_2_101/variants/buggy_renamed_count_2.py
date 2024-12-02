def unique_day(date, possible_birthdays):
    renamed_count = 0
    for i in possible_birthdays:
        if date == i[1]:
            renamed_count += 1
    return renamed_count
    if renamed_count == 1:
        return True
    return False


def unique_month(month, possible_birthdays):
    return


def contains_unique_day(month, possible_birthdays):
    return


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed count to renamed_count
