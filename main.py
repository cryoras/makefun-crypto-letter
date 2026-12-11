import os


# The reread chat makes the friend's shame concrete without blaming them.
# Verifying support through the wallet's help page gives one usable lesson.
# Dinner and shared learning offer company without promising the money back.
LETTER = (
    "Hey,\n"
    "I'm sorry your first try at crypto went like this. "
    "You said the fake wallet-support account sounded so patient. I believe you. "
    "When I fell for one, I kept rereading the chat, looking for the line where I should have known. "
    "The money hurt; feeling foolish made it hard to tell anyone.\n"
    "My rule now is to find support through the wallet's own help page before following their instructions. "
    "Being kind to me didn't make them who they claimed to be.\n"
    "I'm glad you told me. You can be upset about the money here without calling yourself stupid. "
    "Come over for dinner. When you're ready to learn the next bit, I'll sit with you.\n"
    "Love,\nMe"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LETTER + "\n")


if __name__ == "__main__":
    main()
