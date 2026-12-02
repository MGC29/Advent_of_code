import sys

def get_steps(s, idx):
    current_char = "r"
    steps = 0
    for char in s:
        idx_new = idx[char]
        idx_cur = idx[current_char]
        if idx_new <= idx_cur: idx_new += len(idx)
        steps += idx_new - idx_cur
        current_char = char

    return steps

def read_string(input_file):
    s = []
    with open(input_file, "r") as f:
        for line in f:
            s.append(line.strip())

    s = "".join(s)
    return s



if __name__ == "__main__":
    ref_string = "roygbv"
    idx = {j:i for i,j in enumerate(ref_string)}
    
    try:
        input_file = sys.argv[1]
        input_string = read_string(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    steps = get_steps(input_string, idx)
    print("Final number of steps:", steps)