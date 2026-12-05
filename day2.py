

with open("day2input.txt","r") as f:
    input = f.read()


def get_dist(current_char : str, new_char: str) -> int:
    ordering="roygbv"
    cur_i = ordering.find(current_char)
    new_i = ordering.find(new_char)
    if new_i > cur_i:
        return new_i-cur_i

    # we wrapping
    return 6-(cur_i-new_i)

total_dist = 0
current_colour='r'
for c in input:
    dist = get_dist(current_colour, c)
    current_colour = c
    total_dist += dist

print(total_dist)

