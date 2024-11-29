def top_k(lst, k):
    sort = []
    while lst:
        print(sort)
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(sort)
