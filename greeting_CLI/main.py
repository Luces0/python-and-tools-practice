import argparse

from greetings import greeting


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    args = parser.parse_args()

    print(greeting(args.name))


if __name__ == "__main__":
    main()
