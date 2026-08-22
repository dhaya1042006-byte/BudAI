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

from commands.system import (
    shutdown,
    restart,
    sleep,
    lock,
)

# Stores previous search results
last_search_results = []


def execute(command: str):

    global last_search_results

    command = command.lower().strip()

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
    # System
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
    # Browser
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
    # Previous Search Results
    # ==========================================================

    if "first" in command:
        if len(last_search_results) >= 1:
            open_selected(last_search_results[0])
            return f"Opening {os.path.basename(last_search_results[0])}"

    if "second" in command:
        if len(last_search_results) >= 2:
            open_selected(last_search_results[1])
            return f"Opening {os.path.basename(last_search_results[1])}"

    if "third" in command:
        if len(last_search_results) >= 3:
            open_selected(last_search_results[2])
            return f"Opening {os.path.basename(last_search_results[2])}"

    # ==========================================================
    # File Search
    # ==========================================================

    if command.startswith("open"):

        filename = command.replace("open", "").strip()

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

            return f"Opening {os.path.basename(matches[0])}"

        elif len(matches) > 1:

            result = "I found multiple files:\n\n"

            for i, file in enumerate(matches[:10], start=1):
                result += f"{i}. {os.path.basename(file)}\n"

            result += "\nSay:\n"
            result += "• Open first\n"
            result += "• Open second\n"
            result += "• Open third"

            return result

        else:
            return "I couldn't find that file."

    # ==========================================================

    return None