def top_k(lst, k):
    count = 0
    op = []
    renamed_big = lst[0]
    while count < k:
        op += [max(lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed big to renamed_big
