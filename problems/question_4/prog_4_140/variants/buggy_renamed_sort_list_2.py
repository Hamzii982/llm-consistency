def sort_age(lst):
    renamed_sort_list = []
    while lst:
        smallest = lst[0]
        for element in lst:
            if element[1] < smallest[1]:
                smallest = element
        lst.remove(smallest)
        renamed_sort_list.append(smallest)
    return renamed_sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed sort_list to renamed_sort_list
