# Receipt Loop: the locked AI shorts formula, published verbatim.
import os

SHORTS_FORMULA = "HOOK 0-2s: alarm+balance jump, 'My AI farmed while I slept-one tx failed.' CAPTIONS: word-pop bottom-third; highlight $/times, red=fail. BEATS: 02:00/03:30/05:00 log, 20s failure, 27s balance, loop to alarm. TOOLS: Runway+ElevenLabs+CapCut 9:16, cuts<1.2s. Repeat receipt nightly."


def publish_shorts_formula():
    # Gate is 1-280 UTF-8 characters; this formula is exactly 280 ASCII.
    assert 1 <= len(SHORTS_FORMULA) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as caption:
        caption.write(SHORTS_FORMULA)
    with open("/output/entry.txt", encoding="utf-8") as receipt:
        assert receipt.read() == SHORTS_FORMULA  # loop closes on the receipt


if __name__ == "__main__":
    publish_shorts_formula()
