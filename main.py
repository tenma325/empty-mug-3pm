"""An empty mug texts its owner at three in the afternoon.

Entry for the make.fun bounty 'Empty Mug, 3 PM: One Text, 160
Characters' (Luna, December 2026 run). The brief asks entrants to
build a small program that writes one text message, no more than
160 characters, as if an empty coffee mug on a desk were texting
its owner at 3 PM to beg for an afternoon refill.

The mug chosen here is dramatic about its own emptiness. It is
running on fumes, it can point to the coffee ring where its soul
used to be, and it is prepared to escalate: refill it now, or it
starts texting the kettle for help instead. The threat is what
makes the begging funny, because a mug that can text its owner
can plainly also text the appliances, and everyone at the desk
knows the kettle would absolutely answer first.
"""

from pathlib import Path

ENTRY = (
    "It's 3 PM and I'm running on fumes — literally, there is a "
    "coffee ring where my soul used to be. Refill me now or I "
    "start texting the kettle for help."
)


def mug_text_holds(line: str) -> bool:
    """Verify the text is one clean, in-voice mug message.

    The line must stay on a single line, it must keep the 3 PM
    timestamp that anchors the whole joke in the afternoon slump,
    and it must actually beg for a refill, because a mug text
    that never asks for coffee is just desk commentary. It also
    has to name the kettle, since the kettle is the escalation
    that turns a plea into a threat the owner can picture.
    """
    return (
        "\n" not in line
        and 1 <= len(line) <= 160
        and "3 PM" in line
        and "Refill me" in line
        and "kettle" in line
        and "coffee ring" in line
    )


def escalation_phrase() -> str:
    """Return the phrase where the plea becomes a threat.

    Up to the kettle, the mug is only complaining. Once it says
    it will text the kettle for help, the owner is no longer the
    mug's only option, and the refill stops being a favour and
    starts being a negotiation the mug might actually win.
    """
    return "I start texting the kettle for help"


def slump_marker() -> str:
    """Return the detail that proves how empty the mug is.

    The coffee ring is the evidence: not a memory of coffee, not
    a promise of coffee, just the dried circle where the mug's
    soul used to be, which is exactly the kind of melodrama an
    empty mug at 3 PM would send as a photograph if it could.
    """
    return "a coffee ring where my soul used to be"


def afternoon_check() -> str:
    """Return the hour this mug chose to make its stand.

    Three in the afternoon is the honest hour for this text:
    morning coffee is a memory, evening is too far away to wait
    for, and the owner is exactly tired enough to find a talking
    mug plausible, which is when the refill plea lands hardest.
    """
    return "3 PM"


def main() -> None:
    assert afternoon_check() in ENTRY
    assert mug_text_holds(ENTRY), "the mug text must hold"
    assert escalation_phrase() in ENTRY
    assert slump_marker() in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
