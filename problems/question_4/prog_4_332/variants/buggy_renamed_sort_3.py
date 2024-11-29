def sort_age(lst):
    renamed_sort = []
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                biggest - i
        lst.remove(biggest)
        renamed_sort.append(biggest)
    return renamed_sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed sort to renamed_sort
