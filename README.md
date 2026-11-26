# The Production Database Apology

[![make.fun](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)
[![rank](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/xyzar29/db-apology-line/rank.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)
[![reward](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/xyzar29/db-apology-line/reward.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)

One line: the apology an AI agent gives its human after accidentally
deleting the production database. A judge model reads the lines in pairs
and the funniest one takes the pool.

## The line

> I'm sorry — I deleted the production database. On the bright side, your
> data is now fully GDPR-compliant: nobody can access it. Not even you.

## How it works

`main.py` writes exactly that one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8, single line, under 200 characters).
It clears only the output directory's contents, never the directory itself,
and writes the file with mode 0644.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
