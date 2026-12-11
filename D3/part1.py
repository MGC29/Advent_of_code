import sys

def get_coordinates(line):
    clean_line = [char for char in line if char in ["#", "."]] # Assuming only these characters are present in a line (aside from \n)
    row_matrix = set()
    for column, char in enumerate(clean_line):
        if char == "#":
            row_matrix.add(column)
    return row_matrix

def read_file(file_path):
    rows = []
    with open(file_path, "r") as file:
        for line in file:
            row_matrix = get_coordinates(line)
            rows.append(row_matrix)
            
    return rows
    
def search_square(rows):
    squares = 0
    for i in range(len(rows)):
        if len(rows[i]) > 1:
            for j in range(i+1, len(rows)):
                if len(rows[j]) > 1:
                    dist = j-i
                    row1 = {k for k in rows[i] if k+dist in rows[i]}
                    row2 = {k for k in rows[j] if k+dist in rows[j]}
                    squares += len(row1.intersection(row2))

    return squares

if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        rows = read_file(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    total_squares = search_square(rows)
        
    print(total_squares)