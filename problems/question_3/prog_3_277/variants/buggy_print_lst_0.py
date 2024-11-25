def remove_extras(lst):
    print(lst)
    if lst == []:
        return None
    else:
        result = [lst[0]]
        for e in lst:
            if e not in result:
                result.append(e)
            else:
                continue
        return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
