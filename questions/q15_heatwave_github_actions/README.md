# Q15 - Heat-wave GitHub Actions on push

`runner.py` runs the heat-wave summary from the shared weather CSV. GitHub
Actions only runs workflow files at the repository root, so
`.github/workflows/heatwave_on_push.yml` in this folder is a learning copy;
the executable workflow is `../../.github/workflows/heatwave_on_push.yml`.
Both run the same exercise script on pushes and pull requests.

After pushing to GitHub, check the repository's **Actions** tab for the run.
