def top_k(lst, k):
    sort = []
    while lst:
        largest = lst[0]
        for i in lst:
            print(lst)
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(lst)
