def top_k(lst, k):
    sort = []
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
                print(largest)
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(largest)
