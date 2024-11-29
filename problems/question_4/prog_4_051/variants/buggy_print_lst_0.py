def sort_age(lst):
    print(lst)
    final = []
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                biggest = i
        lst.remove(biggest)
        final.append(biggest)
        print(final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
