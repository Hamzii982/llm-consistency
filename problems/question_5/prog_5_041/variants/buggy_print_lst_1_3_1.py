def top_k(lst, k):
    i = 0
    while i + 1 < len(lst):
        if lst[i] < lst[i + 1]:
            lst.extend([i])
            print(lst)
            lst.pop(i)
            i = 0
        else:
            i += 1
    return lst[:k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(lst)
