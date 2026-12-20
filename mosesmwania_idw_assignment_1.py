#Grid in the Assignment
grid = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
]

#Printing each row on its own
for row in grid:
    print(row)

#Looking at each box and getting its position
for r in range(len(grid)):
    for c in range(len(grid[r])):
        value = grid[r][c]  
        print("row", r, "column", c, "value", value)

#Getting the boxes that only have a number
for r in range(len(grid)):
    for c in range(len(grid[r])):
        value = grid[r][c]
        if value is not None:
            print("row", r, "column", c, "value", value)

#Making a list for the boxs that have a number
known_points = []
#Looking at every box and putting the ones with a number in the list 
for r in range(len(grid)):
    for c in range(len(grid[r])):
        value = grid[r][c]
        if value is not None:
            known_points.append((r, c, value))
print(known_points)

#The empty box to fill is row 0, column 1
empty_r = 0
empty_c = 1

#Measuring the distance from the empty box to every box in the list of known values
#Two totals start at 0 (Just like the summation = 0 we did in class)
top = 0
bottom = 0
for point in known_points:
    dx = point[0] - empty_r
    dy = point[1] - empty_c
    d = (dx**2 + dy**2)**0.5
    #Assigning Weights, close boxes will get higher weights while baxes far will get less weight
    w = 1/d**2
    #Adding weight x value to the top & the wight to the bottom
    top = top + w * point[2]
    bottom = bottom + w
    print("distance to", point, "is", d, "weight is", w)
#The top is divided by the bottom
answer = top / bottom
print("The estimated value for the empty box is ", answer)    

#Creating a new grid to keep the final values
new_grid = []
#Finding the empty boxes
for r in range (len(grid)):
    #Empty row to fill
    new_row = []
    for c in range(len(grid[r])):
        value = grid[r][c]
        if value is None:
            print("empty box at row", r, "column", c)
            #Starting the two totals at 0 for this empty box
            top = 0
            bottom = 0
            #Asking every box in the list of known values
            for point in known_points:
                dx = point[0] - r
                dy = point[1] - c
                d = (dx**2 + dy**2)**0.5
                w = 1/d**2
                top = top + w * point[2]
                bottom = bottom + w
            #Average for this specific empty box
            answer = top / bottom 
            print("estimated value is", answer)
            new_row.append(answer)
        else:
            new_row.append(value)
    new_grid.append(new_row)

#Now getting the new grid 
print(new_grid) 

#IDW Function that will take a grid and fill the empty values
def idw(grid):
    #Making a list for the boxs that have a number
    known_points = []
    #Looking at every box and putting the ones with a number in the list 
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            value = grid[r][c]
            if value is not None:
                known_points.append((r, c, value))
    #Creating a new grid to keep the final values
    new_grid = []
    #Finding the empty boxes
    for r in range (len(grid)):
        #Empty row to fill
        new_row = []
        for c in range(len(grid[r])):
            value = grid[r][c]
            if value is None:
                #Starting the two totals at 0 for this empty box
                top = 0
                bottom = 0
                #Asking every box in the list of known values
                for point in known_points:
                    #Distance between the empty box and the known box
                    dx = point[0] - r
                    dy = point[1] - c
                    d = (dx**2 + dy**2)**0.5
                    #Weighting, The close boxes get a higher weight and far boxes get lesser wigght
                    w = 1/d**2
                    #Adding weight x value to the top and the weight to the bottom
                    top = top + w * point[2]
                    bottom = bottom + w
                #Average for this specific empty box
                answer = top / bottom 
                new_row.append(answer)
            else:
                new_row.append(value)
        new_grid.append(new_row)      
    return new_grid

#Using the function on the grid and each row on its own line
result = idw(grid)
for row in result:
    print(row)
