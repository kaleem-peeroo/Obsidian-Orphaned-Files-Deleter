import os
import pathlib
import shutil

from concurrent.futures import ThreadPoolExecutor
from rich.pretty import pprint
from rich import print

VAULT_PATH = pathlib.Path("/Users/kaleem/vault 2.0")
BIN_PATH = pathlib.Path("./deleted_files/")

os.makedirs(BIN_PATH, exist_ok=True)


def move_file_to_bin(path):
    try:
        shutil.move(path, os.path.join(BIN_PATH, os.path.basename(path)))
        # print(f"Moved {os.path.join(BIN_PATH, os.path.basename(path))}")
    except Exception as e:
        print(f"Error moving {path}: {e}")


with open("files.txt", "r") as f:
    ls_files = f.read().splitlines()

ls_files = [f.replace("[[", "").replace("]]", "").replace("- ", "") for f in ls_files]
ls_files = set(ls_files)

ls_vault_filepaths = []
for root, dirs, files in os.walk(VAULT_PATH):
    for file in files:
        ls_vault_filepaths.append(os.path.join(root, file))

ls_paths_to_delete = [
    path for path in ls_vault_filepaths if os.path.basename(path) in ls_files
]

pprint(f"Orphaned Files: {len(ls_files)}")
pprint(f"Vault Files: {len(ls_vault_filepaths)}")
pprint(f"Paths to Delete: {len(ls_paths_to_delete)}")

with ThreadPoolExecutor() as executor:
    executor.map(move_file_to_bin, ls_paths_to_delete)

pprint("Done moving files to bin.")
