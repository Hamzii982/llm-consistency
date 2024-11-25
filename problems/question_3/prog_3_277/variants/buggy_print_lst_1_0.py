def remove_extras(lst):
    if lst == []:
        return None
    else:
        print(lst)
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
# Line 5, column 9: inserted print(lst)
