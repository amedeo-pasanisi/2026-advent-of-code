'''
waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.
Starting at a red waypoint, what distance would the program cause the robot to travel?
'''

data = 'yrogyrrgyorvgoyoogyygvgoyggggyovogogggryygyggyygvygoorgrovvvrgrgggyoryygovogoogggyygooyyrgoyogroryooogggorgrooygvgooooggvoyogvvrooygyggyygyovoyrryogvrgrrvvggrryyoyoyggoooggogyygvgygyggryggoyoyyrgvoyyyyggyvrvggygggrooogrrryrgoryyrrryyvogggogggvgoogroyyyyrgoryooyyyoogvrgroyryoyyoyrryyogooyvyoogrgygggyogyvyogoyrrgyvogyggorvvvgyorogyvrrgrgogyovryggyvvyvygroryvyrygogvgvvgggrygroogoogrgogyrvyvogrvyogrgyrgggyyroorygoorygyoygoorygrvrogrrggrrvryoggrvyovgrooyoogoryryrroryggogyygoovyyggrrggvyggrrrorgrrvgovrgrrgyryyoyvogyyrggvygoroogvgvyvgvvyogoyrrygyygyrogyogggoyvyooryorovyoggovrooovgyyooyryooyygyygoyvyrrogrggyoroorvgogogyrovvooorgyyrrgvggooryyrrrorogroogvoroyovroggogogygrygooggryogvrgggryyvyooooryrgyyrrorrgrogvrgyrogyoryyvogvovogvoooroorrygrvogyorogyooyroyggrogygvgryrororvgygyygyrgyvryrrgryyyyvgrvoyryvggyooyyvvyroyygvgggoryyrrgoyrvovyryggoroygvyrogoyogvvoygrgvvrggovggrgogggogooorggogygvvyrgvgvyrgrgyoggyvgvyooooggooroyooyyvgrovrgyyoyoovrygvogyorrgoggyyyvgyyyvvoyoyrovyyrvygrogooogyyyrrvygogrvgyoooyygvgoygoyrrggroyvgggggygoggro'

COLORS = {c: i for i, c in enumerate("roygbv")}


def solve_part1(program: str) -> int:
    curr = COLORS["r"]
    total_distance = 0
    for ch in program.strip():
        target = COLORS[ch]
        step = (target - curr) % 6 or 6
        total_distance += step
        curr = target
    return total_distance

def solve_part2(program: str) -> int:
    counts = [0] * 6
    for ch in program.strip():
        counts[COLORS[ch]] += 1
    curr = COLORS["r"]
    total_distance = 0
    while True:
        if counts[curr] > 0:
            total_distance += counts[curr] * 6
            counts[curr] = 0
        for dist in range(5, 0, -1):
            nxt = (curr + dist) % 6
            if counts[nxt] > 0:
                total_distance += dist
                counts[nxt] -= 1
                curr = nxt
                break
        else:
            break
    return total_distance

if __name__ == "__main__":
    print("Part 1:", solve_part1(data))
    print("Part 2:", solve_part2(data))
