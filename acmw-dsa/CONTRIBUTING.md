# How to submit your weekly work (no command line needed)

Everything below happens in your web browser on github.com.

## One-time setup

1. Create a free account at [github.com/signup](https://github.com/signup). **Remember your username exactly.**
2. Open this repo and click **Fork** (top right) → **Create fork**.
   You now have your own copy at `github.com/<your-username>/acmw-dsa`.

## Every week

### Step 1: Update your fork
On **your fork's** main page, if you see "This branch is X commits behind", click **Sync fork → Update branch**.
This brings in the new week's page.

### Step 2: Solve the 5 problems
Find them in `weeks/week-XX-.../README.md`. Solve them on your own machine or on LeetCode.

### Step 3: Add your files to your fork

Your files go here (use your **exact GitHub username** and a two-digit week number):

```
submissions/<your-github-username>/week-01/
├── fizz-buzz.cpp
├── running-sum.cpp
├── reverse-string.cpp
├── valid-palindrome.cpp
├── max-consecutive-ones.cpp
└── notes.md
```

**Option A: create files one by one (easiest)**
1. In your fork, click **Add file → Create new file**.
2. In the name box type the full path, e.g. `submissions/your-username/week-01/fizz-buzz.cpp`.
   Typing `/` automatically creates folders.
3. Paste your code, scroll down, click **Commit changes → Commit changes**.
4. Repeat for all 5 solutions and for `notes.md`.

**Option B: upload a folder**
1. On your computer, make a folder named `your-username`, with `week-01` inside it, with your 6 files inside that.
2. In your fork, open the `submissions` folder → **Add file → Upload files**.
3. Drag the `your-username` folder onto the page, then click **Commit changes**.

### Step 4: Open a pull request
1. Go to your fork's main page and click **Contribute → Open pull request**.
2. Check that the title says something like `Week 01: your-username`.
3. Fill in the checklist and click **Create pull request**.

### Step 5: Check the result
A few seconds after you open the PR, a check runs at the bottom of the PR page.
- ✅ **Green tick:** you're done. A mentor will merge it.
- ❌ **Red cross:** click **Details** to see what's missing (wrong folder, fewer than 5 files, no `notes.md`).
  Fix it by adding/editing files in your fork. The PR updates by itself, no need to open a new one.

> If the check says "waiting for approval", that's normal for first-time contributors. We'll approve it.

## What a complete week looks like

- **5 solution files** (`.cpp`, `.java`, `.c` or `.py`)
- **`notes.md`**: a few lines on what was hard and what you learned (a template is in `submissions/_template/`)
- Each solution starts with a short comment header:

  ```cpp
  // Problem: Fizz Buzz
  // Link: https://leetcode.com/problems/fizz-buzz/
  // Approach: loop 1..n, check divisibility by 15, 3, 5 in that order
  // Time: O(n)   Space: O(1)
  ```

## Rules

- Only add files inside **your own** `submissions/<username>/` folder. The automatic check fails PRs that don't.
- Write the solutions yourself. Looking up hints is fine; copy-pasting is not.
- Stuck? Open a **Doubt** issue (Issues tab → New issue). Partial attempts with notes are welcome. Mention it in your PR.
- Be kind. Everyone here is learning.

## Common problems

| Problem | Fix |
|---|---|
| Red cross: "outside your folder" | The folder name must match your GitHub username exactly |
| Red cross: "need 5 solution files" | Add the missing files to the same `week-XX` folder in your fork |
| I don't see the new week | Click **Sync fork → Update branch** on your fork |
| I made a mistake in a file | Open it in your fork → pencil icon → edit → Commit changes |

---

<details>
<summary>Prefer the command line? (optional)</summary>

```bash
git clone https://github.com/<your-username>/acmw-dsa.git
cd acmw-dsa
git remote add upstream https://github.com/<ORG>/acmw-dsa.git
git pull upstream main            # get the latest week
git checkout -b week-01
# add files under submissions/<your-username>/week-01/
git add submissions/<your-username>/week-01
git commit -m "week-01: <your-username>"
git push origin week-01           # then open a PR on GitHub
```
</details>
