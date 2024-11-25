def top_k(lst, k):
    values = []
    while len(values) < k:
        print(values)
        for item in lst:
            greatest = lst[0]
            if item > greatest:
                greatest = item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(values)
