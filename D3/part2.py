# To find a rotation you have to look at tress below and before you
import sys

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

def search_square(tree_coord, matrix):
    # If it's the last row or colum it can not be the "start" of a square
    x = tree_coord[0]
    y = tree_coord[1]
    max_row = len(matrix)
    max_col = len(matrix[0]) # Assuming all rows have the same lenght

    if x + 1 == max_row or y + 1 == max_col:
        return 0
    
    
    # second_tree = [col - y for col in range(y+1, max_col) if matrix[x][col] == 1]

    # squares = 0

    # for dist in row_trees_dist:
    #     if x+dist < max_row:
    #         squares += int(matrix[x+dist][y] == 1 and matrix[x+dist][y+dist] == 1)
                
    # return squares
    return 0


if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        coords, matrix = read_file(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    total_squares = 0

    for coord in coords:
        total_squares += search_square(coord, matrix)
        break 

    print(total_squares)