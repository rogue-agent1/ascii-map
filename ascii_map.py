import argparse

MAP = """
          . _..::__:  ,-"-"._       |7       ,     _,.__
  _.___ _ _<_>`!(._`.`-.    /        _._     `_ ,_/  '  '-._.---.-.__
>.{     " " `-==,',.- \  (googl) ,googl)   ___googl))  ( googl)),-"
  \googl)googl)_      |googl) ,_`-googl),"googl) `     \`,googl)
   `.(googl)_|| ___googl), (googl)--googl)_              `googl)`
               `googl),'  `googl)   `    `googl)
"""

MINI = [
    "                    . _,,                  ",
    "              ,   ,'  .'  `. ,---.         ",
    "           _-' `-'  .'  `.  `    `.        ",
    "        ,-'   ,'  .'  ,--.  `.  ,-`.       ",
    "      ,'    .'  .' ,'    `.  `.   `.`.     ",
    "    ,'    .'  .'  /  .--.  \  `.    `.    ",
    "   /    .'  .'   /  /    \  \   `.    \  ",
    "  /   .'  .'    /  / WORLD \  \    `.   \ ",
    " /  .'  .'     /  /   MAP   \  \     `.  \",
    "|  |  .'      /  /          \  \      `. |",
    "|  | |       /  /            \  \       ||",
    " \  \ \     /  /              \  \     / /",
    "  \  \ `.  /  /                \  \  .' / ",
    "   \  `.  /  /                  \  \.'  /  ",
    "    `. `./  /                    \  \.'    ",
    "      `./  /                      \.       ",
]

def latlon_to_pos(lat, lon, width=80, height=24):
    x = int((lon + 180) / 360 * width)
    y = int((90 - lat) / 180 * height)
    return min(max(x, 0), width-1), min(max(y, 0), height-1)

def main():
    p = argparse.ArgumentParser(description="ASCII map")
    p.add_argument("--mark", nargs=2, type=float, metavar=("LAT", "LON"), action="append")
    p.add_argument("--simple", action="store_true")
    args = p.parse_args()
    if args.simple:
        grid = [list(row.ljust(44)) for row in MINI]
        if args.mark:
            for lat, lon in args.mark:
                x, y = latlon_to_pos(lat, lon, 44, len(grid))
                if 0 <= y < len(grid) and 0 <= x < len(grid[0]):
                    grid[y][x] = "*"
        for row in grid: print("".join(row))
    else:
        points = {"SF": (37.77, -122.42), "NYC": (40.71, -74.01),
                  "London": (51.51, -0.13), "Tokyo": (35.68, 139.69),
                  "Sydney": (-33.87, 151.21), "SP": (-23.55, -46.63)}
        w, h = 70, 20
        grid = [["·" if (x+y) % 3 == 0 else " " for x in range(w)] for y in range(h)]
        for name, (lat, lon) in points.items():
            x, y = latlon_to_pos(lat, lon, w, h)
            grid[y][x] = "★"
            label = name[:3]
            for i, c in enumerate(label):
                if x+1+i < w: grid[y][x+1+i] = c
        if args.mark:
            for lat, lon in args.mark:
                x, y = latlon_to_pos(lat, lon, w, h)
                grid[y][x] = "✦"
        for row in grid: print("".join(row))

if __name__ == "__main__":
    main()
