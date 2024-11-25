def top_k(lst, k):
    count = 0
    op = []
    big = lst[0]
    while count < k:
        op += [max(lst)]
        print(count)
        count += 1
    return op


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 9: inserted print(count)
