def top_k(lst, renamed_k):
    values = []
    while len(values) < renamed_k:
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
# Renamed k to renamed_k
