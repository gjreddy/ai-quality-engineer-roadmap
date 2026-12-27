# Contributing

Thank you for helping. Small fixes are as welcome as new sections.

**Good contributions:** corrections with a source, dead link fixes, better free resources, new lab exercises, clearer wording.

**Before adding a link**
- It is free to read or start, and it teaches something this guide does not already cover.
- You have read or used enough of it to say who it helps.
- If you work for the company behind it, say so in the pull request.

**Style**
- Plain, short sentences. Explain a term the first time you use it.
- Link a source for every number.
- Say when something is an opinion.

**Check your change**

```bash
python3 -m unittest labs.test_labs
```

```bash
python3 scripts/check_links.py
```

Add `--external` to the second command to test web links too. Some sites block automated checks, so open those by hand.
