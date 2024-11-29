def top_k(renamed_lst, k):
    sort, output = ([], [])
    while renamed_lst:
        largest = renamed_lst[0]
        for i in renamed_lst:
            if i > largest:
                largest = i
        renamed_lst.remove(largest)
        sort.append(largest)
    for j in sort:
        output.append(j)
        if len(output) == k:
            break
    return output


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
