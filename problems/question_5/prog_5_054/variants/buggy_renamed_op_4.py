def top_k(lst, k):
    count = 0
    renamed_op = []
    big = lst[0]
    while count < k:
        renamed_op += [max(lst)]
        count += 1
    return renamed_op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed op to renamed_op
