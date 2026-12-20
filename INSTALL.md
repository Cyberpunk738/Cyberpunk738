# Cyberpunk738 profile package
Upload README.md, dark.svg and snake.svg to the root of the public GitHub repository Cyberpunk738/Cyberpunk738. They are already generated; no build step is necessary.

The profile deliberately uses the same dark theme on both GitHub appearance settings. All project links are normal Markdown hyperlinks.

## Regenerate or change the design
Run from this directory:

    python -m pip install -r requirements.txt
    python portrait.py
    python generate.py
    python contributions.py

Or, on Linux/macOS, run ./update.sh.

- avatar.jpg: source GitHub avatar; the silhouette mask in portrait.py is calibrated to this portrait.
- dots.json: generated vector point data; regenerate it after altering the portrait.
- generate.py: edit profile text, colors, stack, layout and achievements here.
- contributions.json: genuine public contribution-level snapshot used to render the map.
- contributions.py: generate the map locally; run python contributions.py --refresh to refresh it from GitHub's public calendar. If the public page format changes, fetching may fail and the existing snapshot is retained.
- snake.svg: original decorative moving snake-style scan trail over the genuine calendar; it does not remove activity squares. Motion may not display in every SVG viewer.
- preview.png and contribution-preview.png: design previews only. It does not need uploading to GitHub.

No action, auto-commit, token, server, or scheduled workflow is required. Refreshing files never pushes changes automatically.

The design and generator were independently created for Afeez Sule; reference: https://github.com/thegreatola/thegreatola (structure inspiration only).
