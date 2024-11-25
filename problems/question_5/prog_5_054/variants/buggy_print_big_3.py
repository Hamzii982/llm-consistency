def top_k(lst, k):
    count = 0
    op = []
    big = lst[0]
    print(big)
    while count < k:
        op += [max(lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 5: inserted print(big)
