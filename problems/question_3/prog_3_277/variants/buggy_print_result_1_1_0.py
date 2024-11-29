def remove_extras(lst):
    if lst == []:
        return None
    else:
        result = [lst[0]]
        for e in lst:
            print(result)
            if e not in result:
                result.append(e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 9, column 13: inserted print(result)
