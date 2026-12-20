def idw(grid): 
    values = [] # a list to store known values and their location
    for l, line in enumerate(grid): # We create a loop to find the known values and their location
        for v, value in enumerate(line): 
            if value is not None: # Check if there is a known value
                values.append((l, v, value)) # Store known points (line,column,value)
    if len(values) == 0: # In case there are no known values, we ask to provide a valid grid 
        print("Please provide a valid grid with at least one known value.")
        return grid
    new_grid = [] # We create a list to store the new grid
    for l,line in enumerate(grid): # Now we create a loop to find the unknown values 
        new_line = [] # Also, we create a list to store the new line/row
        for v, value in enumerate(line):
            if value is None: # Now we will calculate the unknown values using IDW
                weighted_values= 0 #reset totals for each unknown cell
                weights_sum = 0 
                for dl, dv, known_value in values:
                    dl=l-dl # Calculate the row difference between the known value and the unknown value
                    dv=v-dv # Calculate the column difference between the known value and the unknown value
                    distance = ((dl) ** 2 + (dv) ** 2) ** 0.5 # Calculate the Euclidean distance
                    weight =1 / distance**2 # Calculate the weight based on the given formula
                    weighted_values = weighted_values+ weight*known_value # Calculate the divident of the given formula
                    weights_sum = weights_sum +weight # Calculate the divisor of the given formula
                new_line.append(weighted_values /weights_sum) # Calculate the unknown value using the IDW formula
            else:
                new_line.append(value) # if there is a known value, we just append it to the new line
        new_grid.append(new_line) #Append the new line to the new grid
    return new_grid

# Test the function with an example input
example_input = [
 [1.0, None, 3.0],
 [None, None, 2.0],
 [4.0, 5.0, None]
];
result = idw(example_input)
print(result)
print(example_input)
