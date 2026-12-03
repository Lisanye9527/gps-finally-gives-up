import os


LINE = "In 200 feet, pull over and start a new life."
MAX_CHARS = 200


def validated_line():
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry line exceeds the 200 character gate")
    if text != LINE:
        raise ValueError("entry line must not gain or lose whitespace")
    return text


def main():
    line = validated_line()
    output_path = "/output/entry.txt"
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    written = open(output_path, encoding="utf-8").read()
    if written != line:
        raise RuntimeError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
