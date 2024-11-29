def top_k(lst, k):
    count = 0
    op = []
    big = lst[0]
    while count < k:
        print(count)
        op += [max(lst)]
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 9: inserted print(count)
