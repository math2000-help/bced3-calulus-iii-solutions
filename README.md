# Setup

## Before you publish

A GitHub Pages site is visible to anyone who has or finds the address. On a free
account the repository must also be public, so your source files are visible too.
If that is not acceptable, keep the repository private, skip step 3, and preview
on your own computer instead (see the last section).

## 1. Create the repository

On github.com choose New repository. Do not add a README or other starter files.

## 2. Upload the files

Unzip the starter. On the empty repository page, click "uploading an existing
file" and drag in everything inside the `calc-solutions` folder, then Commit.

The `.github` folder is hidden on Mac and Linux and may be skipped. If so, use
Add file > Create new file, type `.github/workflows/docs.yml` as the name, paste
the contents of that file, and Commit.

## 3. Turn on the site

Settings > Pages > Build and deployment > Source: **GitHub Actions**.
Then open the Actions tab, choose Documentation, and click Run workflow.
When it shows a green check, the address appears under Settings > Pages.

## Adding a section

Unzip the file Claude gives you. Drag its `docs` and `latex` folders into
Add file > Upload files, then Commit. The site rebuilds by itself.

## Preview on your own computer (optional)

Install Python, then in a terminal inside this folder:

    pip install zensical==0.1.6
    python scripts/build_figures.py
    zensical serve

Open http://localhost:8000. The second command needs LaTeX and `pdftocairo`;
if it fails, the site still previews, only without figures.
