import sys

### COORDINATES BASED SYSTEM ###

def get_coordinates(line, row):
    clean_line = [char for char in line if char in ["#", "."]] # Assuming only these characters are present in a line (aside from \n)
    row_matrix = []
    coords = []
    for column, char in enumerate(clean_line):
        if char == "#":
            row_matrix.append(1)
            coords.append((row, column))
        else:
            row_matrix.append(0)

    return coords, row_matrix

def read_file(file_path):
    row_count = 0
    tree_coord = []
    tree_matrix = []
    with open(file_path, "r") as file:
        for line in file:
            coords, row_matrix = get_coordinates(line, row_count)
            tree_coord.extend(coords)
            tree_matrix.append(row_matrix)
            row_count += 1
            
    return tree_coord, tree_matrix

def search_square(tree_coord, matrix, other_trees):
    # If it's the last row or colum it can not be the "start" of a square
    x = tree_coord[0]
    y = tree_coord[1]
    max_row = len(matrix)
    max_col = len(matrix[0]) # Assuming all rows have the same lenght

    if x + 1 == max_row or y + 1 == max_col:
        return 0
    
    squares = 0
    second_trees = [tree for tree in other_trees if tree[1] <= y]

    for second_tree in second_trees:
        dist_1 = second_tree[0] - x
        dist_2 = y - second_tree[1]
        
        if y+dist_1 < max_col and x+dist_1+dist_2 < max_row:
            squares += int(matrix[x+dist_2][y+dist_1] == 1 and matrix[x+dist_1+dist_2][y+dist_1-dist_2] == 1)

    return squares

### BYTE BASED SYSTEM ###
def read_file_bits(file_path):
    rows = []
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            bytemask = 0
            for position, char in enumerate(line):
                if char == "#":
                    bytemask |= 1 << position

            rows.append(bytemask)
    return rows

def search_square_bits(rows):
    squares = 0
    max_row = len(rows)
    for x in range(max_row):
        row_val = rows[x]
        if row_val == 0:
            continue

        for a in range(max_row-x):
            for b in range(1, max_row-x-a):
                second_val = row_val & (rows[x+a] >> b)
                
                if second_val == 0:
                    continue
                
                third_val = second_val & (rows[x+b] << a)
                if third_val == 0:
                    continue

                if a <= b:
                    squares += (third_val & (rows[x+a+b] >> (b-a))).bit_count()
                else:
                    squares += (third_val & (rows[x+a+b] << (a-b))).bit_count()

    return squares


if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        # coords, matrix = read_file(input_file)
        rows = read_file_bits(input_file)
    except Exception as e:
        print(e)
        sys.exit()


    print(search_square_bits(rows))
    # total_squares = 0
    # remaining_coords = coords.copy()

    # for coord in coords:
    #     remaining_coords.pop(0)
    #     total_squares += search_square(coord, matrix, remaining_coords)

    # print(total_squares)