def remove_extras(renamed_lst):
    result = []
    for i in renamed_lst:
        if i not in result:
            result += result + i
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
