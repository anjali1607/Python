#28 Flatten a list of lists while removing duplicates.  

list_of_lists = [[1, 2, 3], [4, 5], [1, 2], [6]]
flattened_list = []
# flattened_list = list(set([item for sublist in list_of_lists for item in sublist]))
# print(flattened_list)  # Output: [1, 2, 3, 4, 5, 6]
# print(aggregated_score)         

for sublist in list_of_lists:
    for item in sublist:
        if item not in flattened_list:
            flattened_list.append(item)