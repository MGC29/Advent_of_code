import sys 

def get_nums(file):
    counts = {}
    with open(file, "r") as f:
        for line in f:
            line = line.strip()
            if line.isdigit():
                line = int(line)
                if line not in counts:
                    counts[line] = 0
                counts[line] += 1
    result = [(i,j) for i,j in counts.items()]
    return result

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

def mutliply_top_3(sorted_list):
    final_number = sorted_list[0][0] * sorted_list[1][0] * sorted_list[2][0]
    return final_number

if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        container_list = get_nums(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    sorted_list = merge_sort(container_list)[::-1]
    if len(sorted_list) < 3:
        print("There are less than 3 different IDs")
        sys.exit()

    final_number = mutliply_top_3(sorted_list)
    print("Final result:", final_number)