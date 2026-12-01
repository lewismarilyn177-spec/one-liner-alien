import pathlib, os

LINE = "One star. They invented instant global communication and use it mostly to argue with strangers about what a stranger said."

def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"entry.txt written: {len(LINE)} chars")

if __name__ == "__main__":
    main()
