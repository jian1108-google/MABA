"""Split All_contractor_part2.txt into two files of ~30MB each."""
import os

INPUT = os.path.join(os.path.dirname(__file__), "All_contractor_part2.txt")
OUTPUT1 = os.path.join(os.path.dirname(__file__), "All_contractor_part2a.txt")
OUTPUT2 = os.path.join(os.path.dirname(__file__), "All_contractor_part2b.txt")
TARGET_BYTES = 30 * 1024 * 1024  # 30 MB

def main():
    with open(INPUT, "r", encoding="utf-8", errors="replace") as f:
        header = f.readline()
        assert header, "Empty file or no header"

    with open(INPUT, "r", encoding="utf-8", errors="replace") as fin:
        header = fin.readline()
        with open(OUTPUT1, "w", encoding="utf-8") as out1:
            out1.write(header)
            size1 = len(header.encode("utf-8"))
            for line in fin:
                out1.write(line)
                size1 += len(line.encode("utf-8"))
                if size1 >= TARGET_BYTES:
                    break
        with open(OUTPUT2, "w", encoding="utf-8") as out2:
            out2.write(header)
            for line in fin:
                out2.write(line)

    for path in (OUTPUT1, OUTPUT2):
        mb = os.path.getsize(path) / (1024 * 1024)
        print(f"{os.path.basename(path)}: {mb:.2f} MB")

if __name__ == "__main__":
    main()
