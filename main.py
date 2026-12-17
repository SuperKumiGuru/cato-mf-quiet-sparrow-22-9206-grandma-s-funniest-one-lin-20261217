# A grandma joke about her husband being mad she won't stop teaching him computer basics so he can access family group chat.
def main():
    line = (
        "Your father wants me to stop teaching him about this computer — he says he can't look up your family group chat."
    )
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
