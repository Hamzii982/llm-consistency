def top_k(lst, k):
    values = []
    while len(values) < k:
        for renamed_item in lst:
            greatest = lst[0]
            if renamed_item > greatest:
                greatest = renamed_item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed item to renamed_item
