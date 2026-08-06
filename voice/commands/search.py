import os

SEARCH_ROOT = os.path.expanduser("~")


def find_files(query: str):

    query = query.lower()
    matches = []

    for root, dirs, files in os.walk(SEARCH_ROOT):

        for file in files:

            if query in file.lower():
                matches.append(os.path.join(root, file))

    return matches


def open_selected(path: str):
    os.startfile(path)