# Agent instructions

## Public content

This repository is public. Treat every commit, commit message, ADR, issue and
pull request as published. Never include:

- Commercial, pricing or business-model information. License ADRs cover only
  the license itself.
- Personal background about contributors.
- Private working drafts, including quoting, citing or naming them.
- AWS account numbers, or any ARN or registry address that contains one.
- Credentials, state files or variable files.

Stage files by name instead of using `git add -A`, and review the staged diff
before every commit.

## README.md and INDEX.md

- `README.md` describes how to use a directory and its subdirectories. It does
  not list the files stored there.
- `INDEX.md` lists the files stored in a directory, one line each, with enough
  detail to choose which to open. Create one wherever a directory holds a
  collection, such as `docs/adrs/`.
- To find something, read `INDEX.md` first, then open only the files you need.
- Update `INDEX.md` in the same commit that adds, renames or removes a file it
  lists, or changes that file's status.
