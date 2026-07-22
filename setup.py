import argparse, subprocess
from pathlib import Path

parser = argparse.ArgumentParser()

parser.add_argument('year')
parser.add_argument('day')
parser.add_argument('lang')

args = parser.parse_args()

year = str(args.year)

if int(args.day) < 10:
    day = "0" + args.day
else:
    day = args.day

# Year

if not Path(f"./{year}").is_dir():
    subprocess.run(["mkdir", f"{year}"])

# Day

subprocess.run(["mkdir", f"./{year}/day-{day}"])

if not Path(f"./{year}/{day}/data").is_dir():
    subprocess.run(["mkdir", f"./{year}/day-{day}/data"])

subprocess.run(["touch", f"./{year}/day-{day}/data/part-a.txt"])
subprocess.run(["touch", f"./{year}/day-{day}/data/part-b.txt"])
subprocess.run(["touch", f"./{year}/day-{day}/data/part-c.txt"])

# File

subprocess.run(["touch", f"./{year}/day-{day}/day-{day}.{args.lang}"])

