def remove_extras(lst):
    if lst == []:
        return None
    else:
        result = [lst[0]]
        print(result)
        for e in lst:
            if e not in result:
                result.append(e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(result)
