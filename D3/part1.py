import sys

### ROW BASED SYSTEM ###
def get_rows(line):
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
            row_matrix = get_rows(line)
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
                    squares += len(row1 & row2)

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
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            d = j - i
            squares += (rows[i] & (rows[i] >> d) & rows[j] & (rows[j] >> d)).bit_count()
    return squares

if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        # rows = read_file(input_file)
        rows = read_file_bits(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    # total_squares = search_square(rows)
    total_squares = search_square_bits(rows)
    print(total_squares)