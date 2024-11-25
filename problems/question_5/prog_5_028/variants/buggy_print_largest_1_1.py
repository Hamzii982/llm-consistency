def top_k(lst, k):
    sort = []
    while lst:
        largest = lst[0]
        print(largest)
        for i in lst:
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(largest)
