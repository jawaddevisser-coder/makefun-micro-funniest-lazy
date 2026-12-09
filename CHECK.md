# CHECK.md — local test results

Date: 2026-12-09 (WIB). Entry: `main.py`, run from a read-only copy
(`/tmp/funniest-lazy-ro`, `chmod -R a-w` + `a+rX`) as user `nobody`
with cwd `/`.

## Output content

`entry.txt` (every run):

```text
My to-do list and I have an understanding: I write it, it waits, and neither of us ever brings it up again.
```

- 107 characters (line) + 1 trailing newline = 108 bytes
- UTF-8, single line, within the 1–200 character gate
- sha256: `085af4461ef61d73498c2606a9da20d3548b506290ab5dc2f657870efad38fbd`

## Runs

| Test | Result |
| --- | --- |
| Run 1, `MAKEFUN_OUTPUT_DIR=/tmp/out-lazy`, as `nobody`, cwd `/` | exit 0 |
| Run 2, same output dir, as `nobody`, cwd `/` | exit 0, byte-identical to run 1 (same sha256, `cmp` clean) |
| No-network run (`unshare -n`), as `nobody` | exit 0, same sha256 |
| `/output/entry.txt` path (no env var), as `nobody`, cwd `/` | exit 0, same sha256 |
| Static check | no `socket`/`urllib`/`requests`/`http` imports in `main.py`; stdlib only (`os`) |

Note: one intermediate `/output` run failed with exit 1 while
`/output/entry.txt` was a pre-existing file owned by another user
(shared test directory, concurrent batch builders) — the program
correctly fell through to its fallback instead of crashing on the
first path. After the directory was recreated, the `/output` run
passed (exit 0, same hash as above).

## Kit check

See `node cli/makefun.mjs check` output (run from the kit folder
against this repo worktree); result recorded in the final report.
