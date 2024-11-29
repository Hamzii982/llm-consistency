def sort_age(lst):
    print(lst)
    new_lst = []
    while lst:
        oldest = lst[0]
        for i in range(len(lst)):
            if lst[i][1] > oldest[1]:
                oldest = lst[i]
        lst.remove(oldest)
        new_lst.append(oldest)
    print(new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
