import argparse
from greeting_CLI.src.greetings import greeting

parser = argparse.ArgumentParser()
parser.add_argument('name')
args = parser.parse_args()

print(greeting(args.name))