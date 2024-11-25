def top_k(lst, k):
    for i in range(len(lst)):
        for j in range(len(lst) - 1):
            if lst[j] > lst[j + 1]:
                print(lst)
                lst[j] = lst[j + 1]
                lst[j + 1] = lst[j]
    lst.reverse()
    return lst[:k]
    pass


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 17: inserted print(lst)
