def top_k(lst, k):
    values = []
    print(values)
    while len(values) < k:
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
# Line 3, column 5: inserted print(values)
