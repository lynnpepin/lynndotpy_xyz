#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

# Update link-preview images (static/img/og/), then posts
python3 tools/og_image.py
zola build

# Get commit message and push
read -p "Enter commit message: " commit_message
if [ -z "$commit_message" ]; then
    echo "Commit message is empty; exiting."
    exit 1
fi

git add .
git commit -m "$commit_message" || echo "Nothing to commit; deploying anyway."
git push gh main
git push gl main

# Update website: mirror public/ to the directory Caddy serves.
# --checksum: zola rewrites every file on build, so compare contents, not mtimes.
# No --delete: the server's public/ also holds files uploaded by hand
# (e.g. AgentCollect_Phase1_recordings/, *.mov) that aren't in git.
rsync -rlvz --checksum public/ face:caddyroot/lynndotpy_xyz/public/
