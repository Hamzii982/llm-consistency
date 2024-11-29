def sort_age(lst):
    sort_list = []
    while lst:
        smallest = lst[0]
        for element in lst:
            print(sort_list)
            if element[1] < smallest[1]:
                smallest = element
        lst.remove(smallest)
        sort_list.append(smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(sort_list)
