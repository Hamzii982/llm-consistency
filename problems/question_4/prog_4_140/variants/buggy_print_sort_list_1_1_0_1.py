def sort_age(lst):
    sort_list = []
    while lst:
        smallest = lst[0]
        for element in lst:
            if element[1] < smallest[1]:
                smallest = element
                print(sort_list)
        lst.remove(smallest)
        sort_list.append(smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(sort_list)
