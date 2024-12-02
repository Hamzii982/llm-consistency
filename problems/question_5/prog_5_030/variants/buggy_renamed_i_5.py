def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        largest = lst[0]
        for renamed_i in lst:
            if renamed_i > largest:
                largest = renamed_i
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
# Renamed i to renamed_i
