def sort_age(lst):
    final = []
    while lst:
        renamed_biggest = lst[0]
        for i in lst:
            if i[1] > renamed_biggest[1]:
                renamed_biggest = i
        lst.remove(renamed_biggest)
        final.append(renamed_biggest)
        print(final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed biggest to renamed_biggest
