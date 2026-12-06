def minimum_instructions(barcode):
    for period in range(1, len(barcode) + 1):
        colors = {}

        for position, color in enumerate(barcode):
            if color == '?':
                continue

            slot = position % period
            if slot in colors and colors[slot] != color:
                break
            colors[slot] = color
        else:
            return period

lines = open('day_04/0.in').read().splitlines()
print(sum(minimum_instructions(line) for line in lines))
