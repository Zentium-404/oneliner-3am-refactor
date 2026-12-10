try:
    import os
except ImportError:
    raise SystemExit("The standard-library os module is required.")


TEXT = (
    "Committed at 3 AM: it compiles, the tests are silent, and I have renamed "
    "everything, including the things I understood.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "wb") as output:
        output.write(TEXT.encode("utf-8"))
        os.fchmod(output.fileno(), 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
