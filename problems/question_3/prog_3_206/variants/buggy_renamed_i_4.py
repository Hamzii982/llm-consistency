def remove_extras(lst):
    lst.sort()
    result = []
    for renamed_i in lst:
        if renamed_i not in result:
            result = result + [renamed_i]
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
