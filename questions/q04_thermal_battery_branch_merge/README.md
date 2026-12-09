# Q04 - Thermal battery branch and merge

`battery_monitor.py` displays thermal status counts from the battery dataset.
To practice a feature branch and merge, run these commands from the root,
reviewing conflicts before completing the merge:

```powershell
git switch main
git switch -c model-development
# Edit this exercise's README.md with a short model-development note.
git add questions\q04_thermal_battery_branch_merge\README.md
git commit -m "Document battery model development"
git switch main
git merge --no-ff model-development
git log --oneline --graph --decorate -5
```

If your default branch is not named `main`, substitute its actual name. If
`main` tracks a remote branch, optionally run `git pull --ff-only` before
creating the feature branch.
