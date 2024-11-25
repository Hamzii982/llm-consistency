def remove_extras(lst):
    lst.sort()
    result = []
    for i in lst:
        if i not in result:
            print(result)
            result = result + [i]
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(result)
