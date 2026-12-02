import sys 

def read_string(input_file):
    s = []
    with open(input_file, "r") as f:
        for line in f:
            s.append(line.strip())

    s = "".join(s)
    return s

def count_char(s):
    counts = {}
    for char in s:
        if char not in counts:
            counts[char] = 0
        counts[char] += 1
    return counts

def merge(list1, list2):
    i = j = 0
    sorted_list = []
    while i < len(list1) and j < len(list2):
        num1 = list1[i][1]
        num2 = list2[j][1]
        if num1 <= num2:
            sorted_list.append(list1[i])
            i += 1
        else:
            sorted_list.append(list2[j])
            j += 1

    sorted_list.extend(list1[i:])
    sorted_list.extend(list2[j:])
    return sorted_list

def merge_sort(list):
    if len(list) <= 1:
        return list

    middle_point = len(list) // 2
    return merge(merge_sort(list[:middle_point]), merge_sort(list[middle_point:]))

def get_ordered_dist(counts, current_char, idx):
    dist = []
    for char in counts.keys():
        idx_new = idx[char]
        idx_cur = idx[current_char]
        if idx_new <= idx_cur: idx_new += len(idx)
        steps = idx_new - idx_cur
        dist.append((char, steps))

    return merge_sort(dist)
    
def select_next_step(counts, current_char, idx):
    next_move = get_ordered_dist(counts, current_char, idx)[::-1][0]
    return next_move     

def get_longest_path(s, idx):
    counts = count_char(s)

    current_char, steps = select_next_step(counts, "r", idx)

    while len(counts) != 0:
        if current_char in counts:
            steps += (counts[current_char] -1) * 6
            counts.pop(current_char)

        else:
            next_move =  select_next_step(counts, current_char, idx)
            current_char = next_move[0]      
            steps += next_move[1]

    return steps

if __name__ == "__main__":
    ref_string = "roygbv"
    idx = {j:i for i,j in enumerate(ref_string)}
    
    try:
        input_file = sys.argv[1]
        input_string = read_string(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    print("Longest possible path:", get_longest_path(input_string, idx))