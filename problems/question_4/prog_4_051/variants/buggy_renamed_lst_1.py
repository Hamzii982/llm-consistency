def sort_age(renamed_lst):
    final = []
    while renamed_lst:
        biggest = renamed_lst[0]
        for i in renamed_lst:
            if i[1] > biggest[1]:
                biggest = i
        renamed_lst.remove(biggest)
        final.append(biggest)
        print(final)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
