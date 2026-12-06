from itertools import combinations


try:
    with open('input.txt', 'r') as file:
        print ("found file")
        forest = file.read().splitlines()
except FileNotFoundError:
    print ("file not found, using hardcoded values")
    forest = """
#####
#####
#####
#####
#####
""".strip().splitlines()

def find_tree_corners(forest):
    tree_north_corners =[]
    for row in forest:
        trees = [i for i, c in enumerate(row) if c == "#"]
        tree_north_corners.append(list(combinations(trees, 2)))
    return tree_north_corners
        
def check_for_squares(tree_corners, forest):
    square_count = 0
    for row_num, row in enumerate(tree_corners):

        for n_corners in row:
            potential_square_size=n_corners[1]-n_corners[0]
            search_row = row_num+potential_square_size
            try:
                for lower_corner in tree_corners[search_row]:
                    if n_corners[0] in lower_corner and n_corners[1] in lower_corner:
                        square_count = square_count + 1
            except:
                continue
    return square_count

tree_corners = find_tree_corners(forest)
print ("The solution to part 1 is ", check_for_squares(tree_corners,forest))
