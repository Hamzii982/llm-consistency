def top_k(lst, k):
    renamed_values = []
    while len(renamed_values) < k:
        for item in lst:
            greatest = lst[0]
            if item > greatest:
                greatest = item
        lst.remove(greatest)
        renamed_values.append(greatest)
    return renamed_values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed values to renamed_values
