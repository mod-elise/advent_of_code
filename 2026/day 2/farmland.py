try:
    with open('input.txt', 'r') as file:
        print ("found file")
        program = file.read()
except FileNotFoundError:
    print ("file not found, using hardcoded values")
    program = 'obbvb'

def convert_to_numbers(inputstring):
    mapping = {
            "r": 1, 
            "o": 2, 
            "y": 3, 
            "g": 4,
            "b": 5,
            "v": 6}
    letters = list(inputstring)
    return [mapping[c] for c in letters]

def calculate_distance(program):
    current = 1
    distance = 0
    for next in program:
        distance = distance + distance_between_two(current,next)
        current = next
    return distance

def distance_between_two(first, second):
    if second > first:
        return second-first
    else:
        return 6 - first + second

def rearrange_program(old_program):
    current = 1
    new_program = []
    program_length = len(old_program)
    while len(new_program) < program_length:
        largest_distance = 0
        next_instruction_index=0
        pointer = 0
        for pointer in range(pointer,len(old_program)):
            distance = distance_between_two(current, old_program[pointer])
            if distance > largest_distance:
                largest_distance=distance
                next_instruction=old_program[pointer]
                next_instruction_index=pointer
        new_program.append(next_instruction)
        del old_program[next_instruction_index]
        current = next_instruction
    return new_program

program = convert_to_numbers(program)
distance = calculate_distance(program)
print ("The answer to part 1 is",distance)
print ("The answer to part 2 is",calculate_distance(rearrange_program(program)))
