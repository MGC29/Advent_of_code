import sys

def check_expression(min_exp, chunks):
    min_exp = list(min_exp)
    for chunk in chunks:
        for i, char in enumerate(chunk):
            if char != "?":
                if min_exp[i] == "?":
                    min_exp[i] = char
                elif char != min_exp[i]:
                    return False
    return True
    

def get_price(barcode):
    barcode = barcode.strip("?")
    
    if len(barcode) < 2: return 1 # All ? or only one character

    for price in range(1, len(barcode)+1):
        min_exp = barcode[:price]
        chunks = [barcode[i:i+price] for i in range(0, len(barcode), price)][1:]
        if check_expression(min_exp, chunks):
            return len(min_exp)

def read_file(file):
    price = 0
    with open(file, "r") as f:
        for line in f:
            price += get_price(line.strip())
    return price

if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        cost = read_file(input_file)
    except Exception as e:
        print(e)
        sys.exit()
    print(cost)