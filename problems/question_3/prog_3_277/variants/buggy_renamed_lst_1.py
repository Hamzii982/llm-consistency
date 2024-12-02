def remove_extras(renamed_lst):
    if renamed_lst == []:
        return None
    else:
        result = [renamed_lst[0]]
        for e in renamed_lst:
            if e not in result:
                result.append(e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
