def top_k(renamed_lst, k):
    count = 0
    op = []
    big = renamed_lst[0]
    while count < k:
        op += [max(renamed_lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
