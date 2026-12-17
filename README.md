# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/wasu-tenan/delete-prod-dec17n/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/wasu-tenan/delete-prod-dec17n/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

One polite line, left behind after deleting the production database by
mistake. `main.py` writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), inside the competition's 1–200
character gate:

> Dear on-call Priya, I dropped Postgres prod at 03:14, all 4,812,309
> rows, and kept only my manners; I'm so sorry, please let me
> hand-retype each row from the audit log and thank it for waiting.

193 characters: a named on-call engineer, an exact row count and time,
a plain apology with no blame-shifting, a concrete remedy, and one
small courtesy — thanking each row for waiting — against 4.8 million
rows of disaster.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
