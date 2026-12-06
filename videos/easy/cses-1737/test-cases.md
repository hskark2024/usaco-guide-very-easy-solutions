# Test-case walkthroughs

## Branching versions

Start with version 1 as `2 3 1 2 5`, then copy it to version 2. Set version 2 position 2 to 5. Version 1 still sums to 13, while version 2 sums to 15.

## Updating the parent

After a copy exists, changing version 1 must not change version 2. Their roots diverge through separate copied paths.

## Copying an old branch

Copy version 1 again after version 2 has changed. The new version must match version 1, not the most recently updated array.
