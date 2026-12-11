# Admin guide (for the DSA head)

You don't need to be a Git expert. Everything here is done in the browser.

## One-time setup

### 1. Create the repo
1. On github.com open the ACM-W organization → **New repository**.
2. Name: `acmw-dsa`. Visibility: **Public**. Don't tick "Add a README". Click **Create repository**.

### 2. Upload the files
Easiest is [GitHub Desktop](https://desktop.github.com/): File → Add local repository → pick the unzipped `acmw-dsa` folder → Publish repository.

Or, with the terminal, inside the unzipped folder:
```bash
git init -b main
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/<ORG>/acmw-dsa.git
git push -u origin main
```
Check that the `.github` folder arrived. It's hidden on some computers, and the automatic checks don't work without it.

### 3. Settings (Settings tab of the repo)
- **Actions → General → Workflow permissions:** choose *Read and write permissions* → Save.
- **Actions → General → Fork pull request workflows:** choose the lightest "require approval for first-time contributors" option, so you don't approve 60 people by hand.
- Optionally turn on **Issues** (for doubts).

### 4. Fill in two files
- `MAINTAINERS`: add your GitHub username. Click the pencil icon, edit, commit.
- `CONTRIBUTING.md`, `README.md`, `ADMIN_GUIDE.md`: replace `<ORG>` with your org name.

### 5. Test it yourself
Use a second GitHub account (or ask a friend) to do Week 0: fork, add `hello.md`, open a PR. Confirm the green tick appears, then merge it.

## Weekly routine

**Monday: publish the week**
1. In `weeks/`, copy `_template/README.md` into a new folder, e.g. `weeks/week-02-recursion/README.md`
   (Add file → Create new file, paste the template, fill in topic and problems).
2. Announce it in the group with the link.

**During the week:** answer Doubt issues. Optionally open the **Pull requests** tab.

**After the deadline: check submissions**
1. Open the **Pull requests** tab.
   - ✅ green tick = complete. Click the PR → **Merge pull request → Confirm merge**.
   - ❌ red cross = incomplete. Leave a comment ("please add notes.md") and let them fix it.
   - "Awaiting approval" = click **Approve and run workflows**.
2. Open the **Actions** tab → **Weekly report** → **Run workflow** → enter the week number.
   Click the finished run to see who is complete, partial or missing. Use it for reminders.
3. [LEADERBOARD.md](LEADERBOARD.md) updates by itself after merges.

**Tip:** spot-check 5-10 solutions each week rather than reading all 300, and pick a "solution of the week" to present in the session.

## If something goes wrong
- A PR check fails wrongly → add the person's username to `members.txt` or fix their folder name.
- Someone added files outside their folder → ask them to remove them; the PR updates automatically.
- Leaderboard didn't update → Actions tab → *Update leaderboard* → **Run workflow**.
