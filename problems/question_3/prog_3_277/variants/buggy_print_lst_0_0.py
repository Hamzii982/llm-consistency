def remove_extras(lst):
    if lst == []:
        print(lst)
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
# Line 3, column 9: inserted print(lst)
