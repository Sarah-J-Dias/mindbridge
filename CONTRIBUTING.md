# Contributing

New to Git? Follow these steps for every change. **GitHub Desktop** (https://desktop.github.com) can do all of them with buttons, and small edits to docs or CSVs can be made directly on github.com.

## Setup (once)

1. Install Git: https://git-scm.com/downloads
2. Tell Git who you are:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
3. Clone the repo and install it (see README → Quick start).

## Every change

```bash
git checkout main && git pull            # 1. get the latest code
git checkout -b yourname/short-task      # 2. make a branch
# 3. edit files
python -m unittest discover -s tests     # 4. make sure tests still pass
git add . && git commit -m "Describe the change"
git push -u origin yourname/short-task   # 5. upload the branch
```

Then open a pull request on github.com (a "Compare & pull request" button appears). Sarah reviews and merges.

## Rules

- **Never commit an API key** or a `.env` file. `.gitignore` blocks `.env`, but double-check.
- **No real personal data** anywhere in the repo.
- Any change to `safety/crisis_message.md` or `safety/crisis_keywords.txt` needs Sarah's review.
- Verify every phone number and link in `data/resources.csv` on the official site before adding it.
- If Git shows a merge conflict, stop and ask for help.
