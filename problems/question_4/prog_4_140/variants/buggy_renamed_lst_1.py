def sort_age(renamed_lst):
    sort_list = []
    while renamed_lst:
        smallest = renamed_lst[0]
        for element in renamed_lst:
            if element[1] < smallest[1]:
                smallest = element
        renamed_lst.remove(smallest)
        sort_list.append(smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
