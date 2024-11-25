def top_k(lst, k):
    sort = []
    print(sort)
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(sort)
