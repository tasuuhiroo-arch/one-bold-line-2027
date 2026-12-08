"""Entry for the make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027".

Writes the single bold prediction line to entry.txt.
"""

import os

# One line, one claim, checkable when December 2027 arrives.
ENTRY_TEXT = 'By December 2027, AI agents holding their own crypto wallets will settle more machine-to-machine payments on-chain every day than all human DeFi users combined.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()
