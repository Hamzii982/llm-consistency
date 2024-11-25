def remove_extras(lst):
    lst.sort()
    result = []
    print(result)
    for i in lst:
        if i not in result:
            result = result + [i]
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 5: inserted print(result)
