def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        lst.remove(largest)
        sort.append(largest)
    for renamed_j in sort:
        output.append(renamed_j)
        if len(output) == k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed j to renamed_j
