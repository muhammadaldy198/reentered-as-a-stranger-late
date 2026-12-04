# The stranger loop, in one excuse.
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: security wished me happy birthday, I said 'you too,' "
    "re-entered as a stranger, and got wished it again."
)

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(EXCUSE, encoding="utf-8")
