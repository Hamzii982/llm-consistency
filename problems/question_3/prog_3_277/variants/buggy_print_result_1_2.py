def remove_extras(lst):
    if lst == []:
        return None
    else:
        result = [lst[0]]
        for e in lst:
            if e not in result:
                result.append(e)
            else:
                continue
        print(result)
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 13, column 9: inserted print(result)
