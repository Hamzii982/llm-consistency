def remove_extras(lst):
    result = []
    for i in lst:
        print(result)
        if i not in result:
            result += result + i
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(result)
