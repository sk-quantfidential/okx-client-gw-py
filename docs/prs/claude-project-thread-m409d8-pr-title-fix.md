# fix(epic-CCR-0023): stop PR titles running commands in the check

## Summary

The "Validate PR Title and Branch" workflow pasted the pull request title and branch name straight into its shell
scripts. A crafted title or branch name could therefore run commands on the build machine. Epic: epic-CCR-0023.

## What Changed

- `.github/workflows/pr-checks.yml`: the title, branch name and author now reach the scripts as environment
  variables, which the shell does not run.
- The same file now gives the job read-only access to the repository contents.
- `.claude/plugins/git_quality_standards/workflows/pr-checks.yml`: the same edit, so the copy stays identical.

The title and branch rules do not change. A title that contains quotes used to break the script and now passes when
its format is right.

## Testing

- The workflow steps, old and new, were run locally with ordinary and hostile titles and branch names. The planted
  command ran in the old steps and not in the new ones. Ordinary names gave the same results in both.
