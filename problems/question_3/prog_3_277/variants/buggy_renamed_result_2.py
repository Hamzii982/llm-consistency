def remove_extras(lst):
    if lst == []:
        return None
    else:
        renamed_result = [lst[0]]
        for e in lst:
            if e not in renamed_result:
                renamed_result.append(e)
            else:
                continue
        return renamed_result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed result to renamed_result
