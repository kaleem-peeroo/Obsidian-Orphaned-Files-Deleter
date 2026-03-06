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


def get_files_to_delete():
    with open("files.txt", "r") as f:
        ls_files = f.read().splitlines()

    ls_files = [
        f.replace("[[", "").replace("]]", "").replace("- ", "") for f in ls_files
    ]
    ls_files = set(ls_files)

    return ls_files


def get_vault_filepaths():
    ls_vault_filepaths = []
    for root, dirs, files in os.walk(VAULT_PATH):
        for file in files:
            ls_vault_filepaths.append(os.path.join(root, file))

    return ls_vault_filepaths


def get_paths_to_delete_between_files_and_vault(ls_files_to_delete, ls_vault_filepaths):
    ls_paths_to_delete = [
        vault_path
        for vault_path in ls_vault_filepaths
        if os.path.basename(vault_path) in ls_files_to_delete
    ]
    return ls_paths_to_delete


def main():
    ls_files_to_delete = get_files_to_delete()
    ls_vault_filepaths = get_vault_filepaths()
    ls_paths_to_delete = get_paths_to_delete_between_files_and_vault(
        ls_files_to_delete, ls_vault_filepaths
    )
    ls_undeletable_files = set(ls_files_to_delete) - set(
        os.path.basename(path) for path in ls_paths_to_delete
    )

    with open("undeletable_files.txt", "w") as f:
        for file in ls_undeletable_files:
            f.write(file + "\n")

    pprint(f"Yout want to delete {len(ls_files_to_delete):,} files.")
    pprint(f"There are {len(ls_vault_filepaths):,} files in your vault.")
    pprint(f"I can delete {len(ls_paths_to_delete):,} files from your vault.")
    pprint(
        f"There are {len(ls_undeletable_files):,} files that I can't delete. I've written them to undeletable_files.txt"
    )

    with ThreadPoolExecutor() as executor:
        executor.map(move_file_to_bin, ls_paths_to_delete)

    pprint(f"Done moving {len(ls_paths_to_delete)} files to bin.")


if __name__ == "__main__":
    main()
