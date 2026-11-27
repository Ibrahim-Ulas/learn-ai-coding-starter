---
name: create-and-validate
description: Create or review a SlopLang example program with its exact-output test, then validate the repository. Use whenever asked to add, review, or verify an example and run the final checks in one pass.
---

# Create and Validate

Run two existing skills in order. Their contents are the source of truth; do not
restate or copy their steps here.

## Steps

1. **Create the test program.** Load the `create-test-program` skill and follow
   it in full. If it is already loaded in this conversation, use the loaded
   instructions instead of loading it again.

2. **Validate.** Once the example and its exact-output test are in place, load
   the `validate` skill and follow it from the project root.

3. **Report.** Summarize what changed and which validation checks passed or
   failed. Report failures before proposing fixes.
