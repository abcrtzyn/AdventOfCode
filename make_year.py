# this script makes a new directory with the year
# and then adds 25 directories for days 1 through 25


import os
import sys

if len(sys.argv) != 2:
    print('expected one argument [year]')
    exit(1)

year = int(sys.argv[1])


if year <= 2024:
    max_day = 25
else:
    max_day = 12

for i in range(1,max_day+1):
    # print(f'Day{i:02d}')
    os.makedirs(f'year{year}/Day{i:02d}',exist_ok=True)
