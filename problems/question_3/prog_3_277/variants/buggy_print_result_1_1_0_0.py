def remove_extras(lst):
    if lst == []:
        return None
    else:
        result = [lst[0]]
        for e in lst:
            if e not in result:
                print(result)
                result.append(e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(result)
