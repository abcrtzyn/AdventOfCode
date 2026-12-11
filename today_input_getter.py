# Input getter script
# this script gets today's input
# Use case:
# Get the input for today into the right folder
# set your session cookie variable
# set your user agent string
# then run the program. It will figure out what today is.
# replaces the input rather than skipping if it exists


from datetime import datetime
import os
from pathlib import Path
import sys

import urllib.request
import urllib.error
from zoneinfo import ZoneInfo


SESSION_COOKIE = os.getenv("AOC_SESSION")
if SESSION_COOKIE is None:
    print('Please set your session cookie by running "export AOC_SESSION="session cookie string"')
    exit(1)

USER_AGENT = os.getenv("USER_AGENT")
if USER_AGENT is None:
    print('Please set your user agent string by running "export USER_AGENT="something that identifies you"')
    exit(1)

if len(sys.argv) != 1:
    print('expecting no arguments')
    exit(1)

today = datetime.now().astimezone(ZoneInfo('America/New_York'))
year = today.year
month = today.month
day = today.day

# validate that it the day is valid
# why did I validate for years that happened in the past
# maybe if I choose to refactor this to do something else, I can still validate the date.

if month != 12:
    print('It isn\'t December. Can\'t get input.')
if year >= 2025:
    if day > 12:
        print(f'day must not be greater than 12 for year {year}')
        exit(2)
elif year >= 2015:
    if day > 25:
        print(f'day must not be greater than 25 for year {year}')
else:
    print(f'year {year} does not have an Advent of Code')

folder = Path(f"year{year}/Day{day:02d}")
filepath = folder / "input.txt"

folder.mkdir(parents=True, exist_ok=True)

url = f"https://adventofcode.com/{year}/day/{day}/input"
req = urllib.request.Request(url, headers={"Cookie": f"session={SESSION_COOKIE}", "User-Agent": USER_AGENT})

try:
    with urllib.request.urlopen(req) as response:
        data = response.read().decode('utf-8')
        with open(filepath, 'w') as f:
            f.write(data)
        print(f'Year {year} Day {day}, success')
except urllib.error.HTTPError as e:
    print(f'Year {year} Day {day}, failed')
    raise e


