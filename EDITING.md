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

## How updates reach the site
A small script (`build.py`) reads the table and writes the finished pages. GitHub runs it automatically **every hour**, and again right away whenever `content.csv` changes. To update immediately after editing a Google Sheet: on github.com open this repo, click **Actions > Build site > Run workflow**. The new pages are live about a minute later.

If the Sheet is unreachable, isn't published as CSV, or is empty, the build stops and the site keeps its last good pages. You'll see a red X in the Actions tab.

## Option A (recommended): edit in a Google Sheet
One-time setup (about 5 minutes):
1. Go to sheets.google.com, make a new sheet, then **File > Import > Upload** and choose `content.csv` from this folder. Choose "Replace spreadsheet".
2. **File > Share > Publish to web**. Pick this sheet (not "Entire document"), choose **Comma-separated values (.csv)**, click **Publish**, and copy the link.
3. On github.com, open this repo, click `sheet-url.txt`, click the pencil icon, paste the link as the only line, and click **Commit changes**.

After that, edit only the sheet. Then wait up to an hour, or run the workflow as above.

Notes:
- Anyone with the published link can read the sheet. Don't put anything private in it.
- Dates can be anything: `2026`, `Mar 2026`, `Spring 2026`. The site shows exactly what the cell shows.
- GitHub pauses scheduled runs on a repo with no activity for 60 days. If the hourly updates stop, open Actions and click "Enable workflow", or run it once by hand.

## Option B: no Google, edit on GitHub
Open `content.csv` in this repo on github.com, click the pencil icon, edit, and **Commit changes**. The build runs by itself and the site updates in about a minute. Leave `sheet-url.txt` empty for this option.
