def remove_extras(lst):
    result = []
    for i in lst:
        if i not in result:
            result += result + i
        print(result)
    return result


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 9: inserted print(result)
