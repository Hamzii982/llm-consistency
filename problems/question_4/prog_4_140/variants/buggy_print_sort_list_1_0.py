def sort_age(lst):
    sort_list = []
    while lst:
        print(sort_list)
        smallest = lst[0]
        for element in lst:
            if element[1] < smallest[1]:
                smallest = element
        lst.remove(smallest)
        sort_list.append(smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(sort_list)
