import os
import re
import sys

def is_image_format(text):
    # Regular expression pattern to match the specified image formats
    pattern = re.compile(r'^\s*([a-zA-Z0-9\*._-]+/[a-zA-Z0-9\*._-]+:[a-zA-Z0-9\*._-]+|[a-zA-Z0-9\*._-]+/[a-zA-Z0-9\*._-]+/[a-zA-Z0-9\*._-]+:[a-zA-Z0-9\*._-]+|[a-zA-Z0-9\*._-]+:[a-zA-Z0-9\*._-]+)\s*$', re.MULTILINE)
    lines = text.strip().split('\n')
    for line in lines:
        if not pattern.match(line):
            return False
    return True

def main():
    body = sys.argv[1]
    result = is_image_format(body)
    output = f"is_image_format={str(result).lower()}"
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            print(output, file=stream)
    else:
        print(output)

if __name__ == "__main__":
    main()
