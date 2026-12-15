"""Execute the two notebooks from fresh kernels. Write outputs only on success."""
import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", action="store_true", help="Refresh checked-in notebook outputs")
    args = parser.parse_args()
    paths = sorted((ROOT / "notebooks").glob("0[12]_*.ipynb"))
    if len(paths) != 2:
        raise RuntimeError("Expected both MovieLens notebooks")
    completed = []
    for path in paths:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        runner = NotebookClient(nb, kernel_name="python3", timeout=600)
        runner.execute(cwd=str(path.parent))
        for cell in nb.cells:
            cell.metadata.pop("execution", None)
        nbformat.validate(nb)
        completed.append((path, nb))
        print(path.name, "OK", flush=True)
    if args.save:
        for path, nb in completed:
            nbformat.write(nb, path)


if __name__ == "__main__":
    main()
