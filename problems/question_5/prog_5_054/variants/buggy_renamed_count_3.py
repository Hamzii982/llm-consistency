def top_k(lst, k):
    renamed_count = 0
    op = []
    big = lst[0]
    while renamed_count < k:
        op += [max(lst)]
        renamed_count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed count to renamed_count
