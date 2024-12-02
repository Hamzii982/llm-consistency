def remove_extras(lst):
    lst.sort()
    renamed_result = []
    for i in lst:
        if i not in renamed_result:
            renamed_result = renamed_result + [i]
    return renamed_result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed result to renamed_result
