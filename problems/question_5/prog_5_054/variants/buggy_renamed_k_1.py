def top_k(lst, renamed_k):
    count = 0
    op = []
    big = lst[0]
    while count < renamed_k:
        op += [max(lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
