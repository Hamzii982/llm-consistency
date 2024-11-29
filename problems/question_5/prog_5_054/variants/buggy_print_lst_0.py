def top_k(lst, k):
    print(lst)
    count = 0
    op = []
    big = lst[0]
    while count < k:
        op += [max(lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
