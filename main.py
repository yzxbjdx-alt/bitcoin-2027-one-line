"""One Line for 2027: Bitcoin and AI.

The prediction, and why it is shaped this way:

- The interaction that matters is not agents trading Bitcoin. It is that
  an agent cannot open a bank account: no name, no tax ID, no signature.
  A private key asks for none of those, so Bitcoin is the one form of
  money an agent can actually own rather than merely move for its owner.
- The checkable event: by December 2027 an agent earns a real sum into
  keys only it holds, and then has to hire a human for the one act the
  law reserves to people -- signing. A notary paid in sats is the
  smallest, most visible version of that reversal.
- Confidence is stated plainly at 60%: the pieces (agent wallets,
  Lightning micropayments, paid human tasks) all exist today; what is
  uncertain is whether they join up into one public case by the date.
"""

import os

LINE = (
    "By Dec 2027 an AI agent will earn $10,000 in Bitcoin, keys only it "
    "holds, then pay a notary in sats to stamp what it can't sign — a bank "
    "account needs a name; a private key doesn't. I'd say 60%."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == LINE, "entry.txt read-back does not match the line"
    print(LINE)
    print(f"({len(LINE)} chars, written to {path})")


if __name__ == "__main__":
    main()
