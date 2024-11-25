def remove_extras(lst):
    result = []
    for i in lst:
        if i not in result:
            print(result)
            result += result + i
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(result)
