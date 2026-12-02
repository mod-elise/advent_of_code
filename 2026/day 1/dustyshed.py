from collections import Counter

def find_contraptions_gizmos_apparatuses(allcounted):
    return (Counter(allcounted).most_common(3))

def find_thingamabobs_thingamajigs_screws(allcounted):
    numberofids = len(allcounted)
    return (Counter(allcounted).most_common(numberofids)[-3:])

try:
    with open('input.txt', 'r') as file:
        print ("found file")
        crate_ids = file.read().splitlines()
except FileNotFoundError:
    print ("file not found, using hardcoded values")
    crate_ids = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".strip().splitlines()

crate_ids = [ int(x) for x in crate_ids ]
allcounted = Counter(crate_ids)
 
contraptions_gizmos_apparatuses = find_contraptions_gizmos_apparatuses(allcounted)
thingamabobs_thingamajigs_screws = find_thingamabobs_thingamajigs_screws(allcounted)

print ('solution for part 1 is = ', contraptions_gizmos_apparatuses[0][0] * contraptions_gizmos_apparatuses[1][0] * contraptions_gizmos_apparatuses[2][0])
print ('solution for part 2 is = ', thingamabobs_thingamajigs_screws[0][0] * thingamabobs_thingamajigs_screws[1][0] * thingamabobs_thingamajigs_screws[2][0])