"""Split a contractor file into chunks of ~30MB each (keeps header in each chunk)."""
import os
import sys

TARGET_BYTES = 30 * 1024 * 1024  # 30 MB

def split_file(input_basename, output_basename=None):
    """input_basename e.g. 'All_contractor_part1.txt'. Outputs part1a, part1b, ..."""
    if output_basename is None:
        output_basename = input_basename.replace(".txt", "")
    base_dir = os.path.dirname(__file__)
    input_path = os.path.join(base_dir, input_basename)

    with open(input_path, "r", encoding="utf-8", errors="replace") as f:
        header = f.readline()
        assert header, "Empty file or no header"

    outputs = []
    chunk = 0
    current_size = 0
    out = None

    with open(input_path, "r", encoding="utf-8", errors="replace") as fin:
        header = fin.readline()
        for line in fin:
            if out is None or current_size >= TARGET_BYTES:
                if out is not None:
                    out.close()
                chunk += 1
                suffix = chr(ord("a") + chunk - 1)  # a, b, c, ...
                out_path = os.path.join(base_dir, f"{output_basename}{suffix}.txt")
                out = open(out_path, "w", encoding="utf-8")
                out.write(header)
                current_size = len(header.encode("utf-8"))
                outputs.append(out_path)
            out.write(line)
            current_size += len(line.encode("utf-8"))
    if out is not None:
        out.close()

    for path in outputs:
        mb = os.path.getsize(path) / (1024 * 1024)
        print(f"{os.path.basename(path)}: {mb:.2f} MB")
    return outputs

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "All_contractor_part1.txt"
    split_file(name)
