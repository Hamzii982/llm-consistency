def top_k(lst, k):
    values = []
    while len(values) < k:
        for item in lst:
            greatest = lst[0]
            print(greatest)
            if item > greatest:
                greatest = item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(greatest)
