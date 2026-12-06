"""word-counter: считает слова, символы и примерное время чтения текстового файла."""
import argparse
import re
import sys

WPM = 200  # средняя скорость чтения, слов в минуту


def stats(text):
    words = re.findall(r"\w+(?:[-']\w+)*", text, flags=re.UNICODE)
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    return {
        "lines": lines,
        "words": len(words),
        "chars": len(text),
        "chars_no_spaces": len(re.sub(r"\s", "", text)),
        "read_minutes": len(words) / WPM,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Считает слова, символы и время чтения")
    parser.add_argument("file", nargs="?", help="текстовый файл, если не указан, читается stdin")
    args = parser.parse_args(argv)
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as f:
                text = f.read()
        except OSError as e:
            sys.exit(f"Не получилось открыть файл: {e}")
    else:
        text = sys.stdin.read()
    s = stats(text)
    print(f"строк:            {s['lines']}")
    print(f"слов:             {s['words']}")
    print(f"символов:         {s['chars']}")
    print(f"без пробелов:     {s['chars_no_spaces']}")
    print(f"время чтения:     ~{max(1, round(s['read_minutes']))} мин")


if __name__ == "__main__":
    main()
