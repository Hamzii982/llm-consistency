def remove_extras(lst):
    lst.sort()
    result = []
    for i in lst:
        if i not in result:
            renamed_result = renamed_result + [i]
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed result to renamed_result
