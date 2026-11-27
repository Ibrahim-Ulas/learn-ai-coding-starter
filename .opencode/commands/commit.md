---
description: Review the diff, commit changes with a message, then rebase onto origin/main
---

Review the pending changes, then commit them and update from `main`.

1. Run `git status` and `git diff` (both staged and unstaged) and review what
   changed. Call out anything surprising before committing.

2. Stage the project changes with `git add -A`.

3. Commit using `$ARGUMENTS` as the commit message:

   ```bash
   git commit -m "$ARGUMENTS"
   ```

   If `$ARGUMENTS` is empty, stop and ask for a message instead of inventing one.

4. Run `git pull --rebase origin main`.

5. Report the commit created and the result of the rebase, including any
   conflicts that need resolving.
