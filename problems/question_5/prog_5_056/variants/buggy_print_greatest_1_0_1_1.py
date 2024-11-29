def top_k(lst, k):
    values = []
    while len(values) < k:
        for item in lst:
            greatest = lst[0]
            if item > greatest:
                greatest = item
                print(greatest)
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(greatest)
