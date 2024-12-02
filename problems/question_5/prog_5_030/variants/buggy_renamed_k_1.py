def top_k(lst, renamed_k):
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
        if len(output) == renamed_k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
