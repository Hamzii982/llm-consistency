def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        lst.remove(largest)
        sort.append(largest)
    for j in sort:
        output.append(j)
        if len(output) == k:
            print(lst)
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 13, column 13: inserted print(lst)
