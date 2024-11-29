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
        print(lst)
        output.append(j)
        if len(output) == k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 11, column 9: inserted print(lst)
