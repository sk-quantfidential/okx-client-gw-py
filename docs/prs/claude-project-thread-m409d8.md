# ci(epic-CCR-0023): accept Claude project thread branch names

## Summary

Claude project threads work on branches named `claude/project-thread-<id>`. The name is given to the thread, so it
cannot follow the epic pattern, and the "Validate PR Title and Branch" check failed on it. Epic: epic-CCR-0023.

## What Changed

- `.github/workflows/pr-checks.yml`, `scripts/pre-push-hook.sh`, `scripts/validate-all.sh`, `scripts/create-pr.sh`:
  also accept `claude/project-thread-<id>`, where the id is lower-case letters and digits. The whole name must
  match.
- PR title step: it normally compares the title with the type and epic in the branch name. A Claude branch has
  neither, so for those branches only the format `type(epic-XXX-9999): description` is checked. Titles on all other
  branches are checked as before.
- `.claude/plugins/git_quality_standards/`: the same edits, so the copies stay identical to the files in use.
- `scripts/README.md`: one line on the new form.

## Testing

- The branch and title steps of `pr-checks.yml` were run locally with good and bad names, including ordinary epic
  branches whose title has the wrong type or epic (still rejected).
- `bash -n` on the changed scripts.

## Notes

`create-pr.sh` builds the title from the epic in the branch name, so on a Claude branch it still stops with "Could
not extract epic code".
