def top_k(lst, k):
    sort, output = ([], [])
    while lst:
        renamed_largest = lst[0]
        for i in lst:
            if i > renamed_largest:
                renamed_largest = i
        lst.remove(renamed_largest)
        sort.append(renamed_largest)
    for j in sort:
        output.append(j)
        if len(output) == k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed largest to renamed_largest
