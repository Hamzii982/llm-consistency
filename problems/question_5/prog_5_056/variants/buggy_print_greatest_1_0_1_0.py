def top_k(lst, k):
    values = []
    while len(values) < k:
        for item in lst:
            greatest = lst[0]
            if item > greatest:
                print(greatest)
                greatest = item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(greatest)
