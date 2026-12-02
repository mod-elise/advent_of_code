try:
    with open('input.txt', 'r') as file:
        print ("found file")
        program = file.read()
except FileNotFoundError:
    print ("file not found, using hardcoded values")
    program = 'vbgyor'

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
        if next > current:
            distance = distance + (next-current)
        elif next == current:
            distance = distance + 6
        else:
            distance =  distance + 6 - current + next           
        current = next
    return distance

program = convert_to_numbers(program)
distance = calculate_distance(program)
print ("The answer to part 1 is",distance)