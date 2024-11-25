def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                print(largest)
                largest = i
        lst.remove(largest)
        sort.append(largest)
    for j in sort:
        output.append(j)
        if len(output) == k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(largest)
