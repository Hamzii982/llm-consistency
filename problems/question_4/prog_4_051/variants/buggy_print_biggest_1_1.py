def sort_age(lst):
    final = []
    while lst:
        biggest = lst[0]
        print(biggest)
        for i in lst:
            if i[1] > biggest[1]:
                biggest = i
        lst.remove(biggest)
        final.append(biggest)
        print(final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(biggest)
