def top_k(lst, k):
    for i in range(len(lst)):
        for j in range(len(lst) - 1):
            if lst[j] > lst[j + 1]:
                lst[j] = lst[j + 1]
                lst[j + 1] = lst[j]
    lst.reverse()
    return lst[:k]
    print(lst)
    pass


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 9, column 5: inserted print(lst)
