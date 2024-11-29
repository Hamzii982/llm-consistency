def top_k(renamed_lst, k):
    values = []
    while len(values) < k:
        for item in renamed_lst:
            greatest = renamed_lst[0]
            if item > greatest:
                greatest = item
        renamed_lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
