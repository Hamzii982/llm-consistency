def remove_extras(lst):
    if lst == []:
        return None
    else:
        result = [lst[0]]
        for renamed_e in lst:
            if renamed_e not in result:
                result.append(renamed_e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed e to renamed_e
