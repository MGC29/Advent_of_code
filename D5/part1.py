import sys

class Instructions:
    def __init__(self):
        self.instructions = {}
        self.starters = set()
        self.numbers = set()

    def categorize_instruction(self, inst):
        if "*" in inst:
            self.instructions[inst] = ("mult", int(inst[-1]))

        elif "/" in inst:
            self.instructions[inst] = ("div", int(inst[-1]))

        elif "->" in inst:
            self.instructions[inst] = ("change", int(inst[0]), int(inst[-1]))
            if self.instructions[inst][1] == 0:
                self.starters.add(inst)
        
        elif "oct" in inst:
            self.instructions[inst] = ("oct")

        elif "bksp" in inst:
            self.instructions[inst] = ("bksp")

        else:
            self.instructions[inst] = ("add", int(inst[0]))
            if self.instructions[inst][1] != 0:
                self.starters.add(inst)

    def add_instructions(self, inst):
        for char in inst: 
            self.categorize_instruction(char)

    def get_number(self, inst, num):
        if inst[0] == "add": return self.add(num, inst[1])
        if inst[0] == "mult": return self.multiply(num, inst[1])
        if inst[0] == "div": return self.divide(num, inst[1])
        if inst[0] == "change": return self.change(num, inst[1], inst[2])
        if inst == "oct": return self.octal(num)
        if inst == "bksp": return self.remove(num)
    
    def get_combinations(self, instructions, size):
        instructions = list(instructions)
        if size == 0:
            return [[]]
        
        combinations =[]
        for i in range(0, len(instructions)):

            current_instruction = instructions[i] 

            remaining = self.get_combinations(instructions, size-1)

            for p in remaining:
                combinations.append([current_instruction, *p])
            
        return combinations
      
    def generate_numbers(self, max = 3): 
        if len(self.starters) == 0:
            return 0
        
        for starter in self.starters:
            starter_num = self.get_number(self.instructions[starter], 0) 
            self.numbers.add(starter_num)

            for i in range(1, max):
                combinations = self.get_combinations(self.instructions, i)
                for combination in combinations:
                    to_mod = starter_num
                    for instruction in combination:
                        next_num = self.get_number(self.instructions[instruction], to_mod)
                        to_mod = next_num
                    self.numbers.add(next_num)

    def num_sum(self):
        return sum(self.numbers)
    
    def add(self, num, new):
        if num == 0: return new
        return int(str(num) + str(new)) 

    def multiply(self, num, new):
        return num * new

    def divide (self, num, new):
        return num // new

    def change(self, num, old, new):
        return int(str(num).replace(str(old), str(new)))

    def octal(self, num, base = 8):
        if num == 0: return 0
        new = []
        while num > 0:
            new.append(str(num%base))
            num = num // base
        return int("".join(new[::-1]))

    def remove(self, num):
        if len(str(num)) == 1: return 0
        return int(str(num)[:-1])



def get_instructions(file): 
    instructions = Instructions()
    with open(file, "r") as f:
        for line in f:
            line = line.strip().split(" ")
            line = (i.strip("[").strip("]") for i in line)
            instructions.add_instructions(line)

    return instructions

        
if __name__ == "__main__":
    try:
        input_file = sys.argv[1]
        instructions = get_instructions(input_file)
    except Exception as e:
        print(e)
        sys.exit()

    instructions.generate_numbers()
    print(instructions.num_sum())