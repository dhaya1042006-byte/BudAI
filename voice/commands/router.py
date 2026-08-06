import os

from commands.search import find_files, open_selected

from commands.browser import (
    open_google,
    open_youtube,
    open_github,
    open_chatgpt,
    open_gmail,
    google_search,
    youtube_search,
    chatgpt_search,
)

from commands.apps import (
    open_chrome,
    open_vscode,
    open_notepad,
    open_calculator,
)

from commands.files import (
    open_downloads,
    open_documents,
    open_desktop,
    open_pictures,
    open_music,
    open_videos,
)

import re

from commands.system import (
    shutdown,
    restart,
    sleep,
    lock,
    set_volume,
    increase_volume,
    decrease_volume,
    toggle_mute,
    set_brightness,
    increase_brightness,
    decrease_brightness,
)

NUMBER_MAP = {
    "1": 1, "1st": 1, "first": 1, "one": 1,
    "2": 2, "2nd": 2, "second": 2, "two": 2,
    "3": 3, "3rd": 3, "third": 3, "three": 3,
    "4": 4, "4th": 4, "fourth": 4, "four": 4,
    "5": 5, "5th": 5, "fifth": 5, "five": 5,
    "6": 6, "6th": 6, "sixth": 6, "six": 6,
    "7": 7, "7th": 7, "seventh": 7, "seven": 7,
    "8": 8, "8th": 8, "eighth": 8, "eight": 8,
    "9": 9, "9th": 9, "ninth": 9, "nine": 9,
    "10": 10, "10th": 10, "tenth": 10, "ten": 10,
}


def extract_selected_number(command: str) -> int | None:
    digit_match = re.search(r"\b(\d{1,2})\b", command)
    if digit_match:
        val = int(digit_match.group(1))
        return val

    words = re.findall(r"\b\w+\b", command.lower())
    for word in words:
        if word in NUMBER_MAP:
            return NUMBER_MAP[word]

# Stores previous search results
last_search_results = []


def execute(command: str):

    global last_search_results

    command = command.lower().strip()

    # ==========================================================
    # System Controls (Volume & Brightness)
    # ==========================================================

    if "mute" in command or "unmute" in command:
        return toggle_mute()

    vol_match = re.search(r"(?:set|change|turn)?\s*volume\s*(?:to|at)?\s*(\d{1,3})", command)
    if vol_match:
        val = int(vol_match.group(1))
        return set_volume(val)

    if any(phrase in command for phrase in ["volume up", "increase volume", "turn up volume", "turn up the volume", "raise volume"]):
        return increase_volume(15)

    if any(phrase in command for phrase in ["volume down", "decrease volume", "turn down volume", "turn down the volume", "lower volume"]):
        return decrease_volume(15)

    bright_match = re.search(r"(?:set|change|turn)?\s*brightness\s*(?:to|at)?\s*(\d{1,3})", command)
    if bright_match:
        val = int(bright_match.group(1))
        return set_brightness(val)

    if any(phrase in command for phrase in ["brightness up", "increase brightness", "turn up brightness", "raise brightness", "brighter"]):
        return increase_brightness(15)

    if any(phrase in command for phrase in ["brightness down", "decrease brightness", "turn down brightness", "lower brightness", "dim screen", "dim display", "darker"]):
        return decrease_brightness(15)

    # ==========================================================
    # Apps
    # ==========================================================

    if "chrome" in command:
        open_chrome()
        return "Opening Chrome"

    if "vs code" in command or "vscode" in command:
        open_vscode()
        return "Opening VS Code"

    if "notepad" in command:
        open_notepad()
        return "Opening Notepad"

    if "calculator" in command or "calc" in command:
        open_calculator()
        return "Opening Calculator"

    # ==========================================================
    # Folders
    # ==========================================================

    if "downloads" in command:
        open_downloads()
        return "Opening Downloads"

    if "documents" in command:
        open_documents()
        return "Opening Documents"

    if "desktop" in command:
        open_desktop()
        return "Opening Desktop"

    if "pictures" in command:
        open_pictures()
        return "Opening Pictures"

    if "music" in command:
        open_music()
        return "Opening Music"

    if "videos" in command:
        open_videos()
        return "Opening Videos"

    # ==========================================================
    # System Actions
    # ==========================================================

    if "lock" in command:
        lock()
        return "Locking your PC"

    if "restart" in command:
        restart()
        return "Restarting your PC"

    if "shutdown" in command:
        shutdown()
        return "Shutting down your PC"

    if "sleep" in command:
        sleep()
        return "Putting your PC to sleep"

    # ==========================================================
    # Browser Commands
    # ==========================================================

    if command == "open google":
        open_google()
        return "Opening Google"

    if command == "open youtube":
        open_youtube()
        return "Opening YouTube"

    if (
        "github" in command
        or "git hub" in command
        or "git-hub" in command
    ):
        open_github()
        return "Opening GitHub"

    if command == "open chatgpt":
        open_chatgpt()
        return "Opening ChatGPT"

    if command == "open gmail":
        open_gmail()
        return "Opening Gmail"

    if (
        command.startswith("search google for")
        or command.startswith("google search for")
    ):
        query = (
            command.replace("search google for", "")
            .replace("google search for", "")
            .strip()
        )

        google_search(query)
        return f"Searching Google for '{query}'"

    if (
        command.startswith("search youtube for")
        or command.startswith("youtube search for")
    ):
        query = (
            command.replace("search youtube for", "")
            .replace("youtube search for", "")
            .strip()
        )

        youtube_search(query)
        return f"Searching YouTube for '{query}'"

    if (
        command.startswith("search chatgpt for")
        or command.startswith("chatgpt search for")
    ):
        query = (
            command.replace("search chatgpt for", "")
            .replace("chatgpt search for", "")
            .strip()
        )

        chatgpt_search(query)
        return f"Searching ChatGPT for '{query}'"

    # ==========================================================
    # Previous Search Results Selection
    # ==========================================================

    if last_search_results:
        num = extract_selected_number(command)
        if num is not None:
            idx = num - 1
            if 0 <= idx < len(last_search_results):
                chosen_file = last_search_results[idx]
                open_selected(chosen_file)
                filename = os.path.basename(chosen_file)
                last_search_results = []
                return f"Opening {filename}"
            else:
                return f"Invalid selection. Please say a number between 1 and {len(last_search_results)}."

    # ==========================================================
    # File Search
    # ==========================================================

    if command.startswith("open") or command.startswith("search for") or command.startswith("find"):

        filename = (
            command.replace("open", "")
            .replace("search for", "")
            .replace("find", "")
            .strip()
        )

        # Skip browser keywords
        reserved = [
            "google",
            "youtube",
            "github",
            "chatgpt",
            "gmail",
        ]

        if filename in reserved:
            return None

        # Remove filler words
        for word in [
            "the ",
            "my ",
            "a ",
            "an ",
            "file ",
            "document ",
            "folder ",
            "directory ",
        ]:
            if filename.startswith(word):
                filename = filename[len(word):]

        print(f"Searching for: {filename}")

        matches = find_files(filename)

        print(matches)

        last_search_results = matches

        if len(matches) == 1:

            open_selected(matches[0])
            last_search_results = []
            return f"Opening {os.path.basename(matches[0])}"

        elif len(matches) > 1:

            result = f"I found {len(matches)} files:\n\n"

            for i, file in enumerate(matches[:10], start=1):
                result += f"{i}. {os.path.basename(file)}\n"

            result += "\nSay the number of the file you want to open."

            return result

        else:
            return "I couldn't find that file."

    # ==========================================================

    return None