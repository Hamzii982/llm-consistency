def sort_age(lst):
    final = []
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                biggest = i
                print(final)
        lst.remove(biggest)
        final.append(biggest)
        print(final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(final)
