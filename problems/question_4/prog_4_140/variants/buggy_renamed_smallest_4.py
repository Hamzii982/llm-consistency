def sort_age(lst):
    sort_list = []
    while lst:
        renamed_smallest = lst[0]
        for element in lst:
            if element[1] < renamed_smallest[1]:
                renamed_smallest = element
        lst.remove(renamed_smallest)
        sort_list.append(renamed_smallest)
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed smallest to renamed_smallest
