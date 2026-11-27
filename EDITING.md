# How to edit this site

All of the text on the site lives in one table with six columns:
`page, section, date, text, link_text, url`.
Each row is one line on the site. You never need to touch the HTML.

| page | what it controls |
|---|---|
| `settings` | Home page and footer details. The `section` column is the setting name and `text` is its value: `bio`, `advisor`, `advisor_url`, `email`, `cv_url`, `photo`, `arxiv_url`, `scholar_url`, `github_url`, `affiliation` |
| `news` | News list on Home |
| `research` | Research page (grouped by `section`, e.g. Publications, Preprints, Talks) |
| `teaching` | Teaching page |
| `projects` | Projects page |

Tips: wrap text in `*stars*` for *italics*. Text that starts with `[` shows as grey italic, which is how placeholders look. Leave `date`, `link_text` or `url` empty if you don't need them. Set `photo` to a link or a file name in this folder to show a photo, or to `none` to hide the photo box. Add a new row anywhere. New sections appear automatically.

## Option A (recommended): edit in a Google Sheet. No GitHub needed after setup.

One-time setup (about 5 minutes):
1. Go to sheets.google.com, make a new sheet, then **File > Import > Upload** and choose `content.csv` from this folder. Choose "Replace spreadsheet".
2. **File > Share > Publish to web**. Pick this sheet (not "Entire document"), choose **Comma-separated values (.csv)**, click **Publish**, and copy the link.
3. On github.com, open this repo, click `config.js`, click the pencil icon, paste the link between the quotes after `SHEET_CSV_URL =`, and click **Commit changes**.

After that, just edit the sheet. Changes show up on the site within a few minutes (Google caches published sheets for about 5 minutes). If the sheet is ever unreachable, the site falls back to `content.csv`.

Notes:
- Anyone with the published link can read the sheet. Don't put anything private in it.
- Visitors' browsers load the sheet from Google when they open a page.
- Link-column cells that you type as plain years (like 2026) are fine. The published CSV keeps exactly what the cell shows.

## Option B: no Google, edit on GitHub
Open `content.csv` in this repo on github.com, click the pencil icon, edit, and **Commit changes**. The site updates in about a minute. Leave `SHEET_CSV_URL` empty in `config.js` for this option.
