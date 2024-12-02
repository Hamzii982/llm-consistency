def sort_age(lst):
    renamed_sort = []
    while lst:
        biggest = 0
        for i in lst:
            if i[1] > biggest:
                biggest = i[1]
        lst.remove(i)
        renamed_sort.append(i)
    return renamed_sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed sort to renamed_sort
