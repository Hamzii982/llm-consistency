def sort_age(lst):
    sort_list = []
    while lst:
        smallest = lst[0]
        for renamed_element in lst:
            if renamed_element[1] < smallest[1]:
                smallest = renamed_element
        lst.remove(smallest)
        sort_list.append(smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed element to renamed_element
