def top_k(lst, k):
    count = 0
    op = []
    big = lst[0]
    while count < k:
        op += [max(lst)]
        count += 1
        print(count)
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(count)
