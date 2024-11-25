def top_k(lst, k):
    values = []
    while len(values) < k:
        for item in lst:
            print(values)
            greatest = lst[0]
            if item > greatest:
                greatest = item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(values)
