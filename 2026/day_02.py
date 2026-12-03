from itertools import cycle

INPUT = "bbvrgrbgogrbvrbgbrrbgogbvgbvrgvgbvrgovboggrovvvgvrgvrvogrrrbvgrbrggbbvbrgbgvvrrogvvobvgggrbogvvvbororobvgggbgbgrogvrgvvggbbvvbrggbgvgvggbovgbrrvrgrgggrgbrgbgbgobvbvvbbbbgbvgvrrrgrgrgrbggobbgbgvbvgrbgbrbvrovvvvbroobgvbbogovgroogbvgrvrgggvrroobgvbbgvorgvgogbobgobvvgoggrbrgbrgbgbbgogbvgrobbbvgvvgvrgbrbgbgvggrrbrovgggbrbvrgborrggvbbvbgbvrgvbvrbgggbrovgbobbvgrvbboggrrrbbrborovogvrrbororgvbrbobgovbbbvrbogvbogvgvbrorbbrbbggrogggbrgobbrggoogrogvrbvvrgvgvgggbvovobrvggvggbrbggrvboorbborbbggbrgggvgvgbogbbrogvbrggvrogrvvgvgbbvovgrgbgbgvvgvrvrbbrggbgvbbvbbbrbvborrbvvrgbrorbvvrvggboogbrvorbbovbgrrggbrvogvgvggbvbvgorggggrvrvvogbvorgvgbgggvggrgovbvgrvboovgovbbgorgovgbgoboggrvvvbgbvvvvvbbogvrbrvogrbrgvggrrrgbvgbbgrgbbggbrbgvrbgorbvbvgvgbbobrbbbobgvvvogvvvrbrgvvbgbbgogrgrgggvrrogbrbrrrbrrgbvrvbvrvovbvgbbbbgggggvbgbvgrgbbvbvgrgvrovvgvrggvvgvboborbrbobgbrbggbvrvgogbbgggvbvbvbbbrggbggvbrvbgrrbvgvgbgoogbgrrgrgrvrrvgrbbbggvvbbobobvvoobrrvvvvbrbbogrvoobogbgorvbgrbgbvbgvvvobrbbgvgborrobrrgbbrogvorggborbrgvogvrobv"

EXAMPLE_1_PROGRAM = "obbvb"
EXAMPLE_1_SOLUTION = 16

EXAMPLE_2_PROGRAM = "roygbv"
EXAMPLE_2_SOLUTION = 11

EXAMPLE_3_PROGRAM = "vbgyor"
EXAMPLE_3_SOLUTION = 30

EXAMPLE_4_PROGRAM = "vvvvvv"
EXAMPLE_4_SOLUTION = 35

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]


def travel(program: str):
    waypoints = cycle(WAYPOINTS)
    total = 0
    next(waypoints)

    for c in program:
        next_waypoint = next(waypoints)
        total += 1
        while c != next_waypoint:
            next_waypoint = next(waypoints)
            total += 1

    waypoints = cycle(WAYPOINTS)
    return total


def main():
    assert travel(EXAMPLE_1_PROGRAM) == EXAMPLE_1_SOLUTION
    assert travel(EXAMPLE_2_PROGRAM) == EXAMPLE_2_SOLUTION
    assert travel(EXAMPLE_3_PROGRAM) == EXAMPLE_3_SOLUTION
    assert travel(EXAMPLE_4_PROGRAM) == EXAMPLE_4_SOLUTION

    print("Part 1:", travel(INPUT))


if __name__ == "__main__":
    main()
