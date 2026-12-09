lines = open("day_08/0.in").read().splitlines()
seed = lines[0].split(': ')[1]
pw_start = int(lines[1].split(': ')[1])
pw_len = int(lines[2].split(': ')[1])

N = 0
seed = ' ' + seed
while len(seed) < pw_start + pw_len:
    seed += seed[2*N+1:N:-1]
    N += 1
    # print(f"{N}: {seed}")
print(seed[pw_start:pw_start+pw_len])
