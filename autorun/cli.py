import argparse
from .core import start

def main():
    parser = argparse.ArgumentParser(
        description="Auto-restart Python script on file changes"
    )
    parser.add_argument("file", help="Python file to run")
    args = parser.parse_args()
    start(args.file)

if __name__ == "__main__":
    main()
