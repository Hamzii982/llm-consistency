def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                renamed_largest = i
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
# Renamed largest to renamed_largest
