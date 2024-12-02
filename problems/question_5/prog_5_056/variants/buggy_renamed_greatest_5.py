def top_k(lst, k):
    values = []
    while len(values) < k:
        for item in lst:
            renamed_greatest = lst[0]
            if item > renamed_greatest:
                renamed_greatest = item
        lst.remove(greatest)
        values.append(greatest)
    return values


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed greatest to renamed_greatest
