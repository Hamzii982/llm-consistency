def remove_extras(lst):
    result = []
    print(result)
    for i in lst:
        if i not in result:
            result += result + i
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(result)
