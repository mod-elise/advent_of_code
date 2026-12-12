from itertools import product

def extract_instruction(instruction):
    instruction = instruction.replace("[", "")
    return instruction.replace("]", "")

def get_operation(instruction):
    if len(instruction) == 1:
        return "append"
    elif instruction[0] == "*":
        return "multiply"
    elif instruction[0] == "/":
        return "divide"
    elif "->" in instruction:
        return "replaces"
    elif instruction == "oct":
        return "octal"
    elif instruction == "bksp":
        return "backspace"
    else:
        exit ("invalid operation")

def append(display, instruction):
    if display == "0":
        return instruction
    else:
        return display + instruction

def multiply(display, instruction):
    return str((int(display) * int(instruction)))

def divide(display, instruction):
    return str((int(display) // int(instruction)))

def replaces(display, instruction):
    return display.replace(instruction[0:1], instruction[-1:])

def octal (display):
    result = str(oct(int(display)))
    return str(result.replace("0o", ""))

def backspace (display):
    result = display[:-1]
    if result == "":
        result = "0"
    return result

def get_reachables(instructions, max_buttons, min_buttons):
    reachable_numbers = [0]
    for r in range (max_buttons, min_buttons, -1):
        for small_instructions in product(instructions, repeat=r):
            display = "0"
            for instruction in small_instructions:
                instruction = extract_instruction(instruction)
                operation = get_operation(instruction)
                if operation == "append":
                    display = append(display, instruction)
                elif operation == "multiply":
                    display = multiply(display, instruction[1:])
                elif operation == "divide":
                    display = divide(display, instruction[1:])
                elif operation == "replaces":
                    display = replaces(display, instruction)
                elif operation == "octal":
                    display = octal (display)
                elif operation == "backspace":
                    display = backspace(display)
            reachable_numbers.append(display)
    return reachable_numbers

def sum_numbers(numbers):
    sum = 0
    for number in numbers:
        sum = sum + int(number)
    return sum

def explore_node(number, instructions, seen, queue):
    queue.remove(number)
    for instruction in instructions:
        instruction = extract_instruction(instruction)
        operation = get_operation(instruction)
        if operation == "append":
            result = append(number, instruction)
        elif operation == "multiply":
            result = multiply(number, instruction[1:])
        elif operation == "divide":
            result = divide(number, instruction[1:])
        elif operation == "replaces":
            result = replaces(number, instruction)
        elif operation == "octal":
            result = octal (number)
        elif operation == "backspace":
            result = backspace(number)
        if result not in seen and len(result) < 5:
            seen.append(result)
            queue.append(result)


instructions = "[0->7] [/2] [1] [*8] [1->9] [oct] [*7] [bksp] [3]".split()
reachable_numbers = set(get_reachables(instructions,3,0))
sum = sum_numbers(reachable_numbers)
print ("The answer to part 1 is ", sum)

seen = ["0"]
queue = ["0"]

explore_node("0",instructions,seen, queue)

while len(queue) != 0:
    for item in queue:
        explore_node(item,instructions,seen, queue)

sum = sum_numbers(seen)
print ("The answer to part 2 is ", sum)
