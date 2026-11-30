# Atlas service capacity

What Atlas can handle, what we recommend, and what happens at and beyond each limit.

The numbers come from the limits tests of 29–30 November 2026, run against the real engine. Stand-ins replaced Google Drive and Ollama so the tests could cut the internet, crash the model and fill the disk on purpose. One real screening with `qwen3:8b` was also run, on fictional data only. Test machine: Apple M5, 10 cores, 16 GB memory, macOS 27.2. Where a figure is an estimate rather than a measurement, it says so.

## At a glance

| | Recommended | Tested | Hard limit |
|---|---|---|---|
| Students in one screening | **up to 1,000** (up to 200 on a laptop without a graphics chip) | 20,000 end to end; 300,000 loaded | No fixed cap. The file size and the time it takes are the real limits. |
| Student list file | up to 50,000 rows | 300,000 rows (.xlsx) | **20 MB** |
| Rows in a .csv | | 100,000 (15 MB) | about **130,000** (fills 20 MB at about 150 bytes per row) |
| Rows in a .xlsx | | 300,000 (14 MB) | about **420,000** (fills 20 MB at about 48 bytes per row) |
| Columns | the 10 Atlas reads | 1,010 | No limit apart from the 20 MB |
| One résumé | | | **20 MB**; the first **10 pages** are read |
| Criteria prompt | | | **8,000 characters** |
| Free disk space | 1 GB or more | | Pauses below **200 MB**; continues by itself above **300 MB** |

## How long a screening takes

The engine moves about **21 résumés a second** through download, reading and bookkeeping (measured: 20,000 students in 14½ minutes with an instant stand-in model). The AI model is always the slow part: each résumé is one model call of several seconds or more. So time is the real limit on how many students fit in a screening.

| Computer | Seconds per résumé | 100 students | 1,000 students | 5,000 students |
|---|---|---|---|---|
| Apple M5, 16 GB (measured, `qwen3:8b`) | about 16 | about 27 min | about 4.5 h | about 22 h |
| Typical Apple silicon Mac (Atlas's own planning figure) | about 35 | about 1 h | about 10 h | about 2 days |
| Windows laptop with an NVIDIA graphics card (planning figure) | about 15 | about 25 min | about 4 h | about 21 h |
| Windows laptop, processor only (planning figure) | about 140 | about 4 h | about 39 h | about 8 days |

The planning figures are what Atlas's time estimate assumes before it has measured anything (`engine/estimate.py`); after 5 résumés it switches to the speed it actually measures. A smaller model (for example `qwen3:4b`) is faster but less careful.

**Recommendations**

- Up to **1,000 students** per screening on a Mac or a laptop with a graphics card. That's an overnight run.
- Up to **200 students** per screening on a laptop without a graphics chip. Atlas warns when an estimate is over 4 hours.
- For bigger lists, split them (by department, for example) into several screenings. The engine handles more without trouble (20,000 were tested), but a run of several days is exposed to every power cut and update in that time. Nothing is lost when that happens, but someone has to press Resume.
- Keep the computer plugged in. Atlas keeps the computer awake while a screening runs. Closing a laptop's lid can still put it to sleep; the screening then continues where it stopped once the laptop wakes.

**Downloads** are spaced one per second (at most 3,600 an hour), which keeps Google Drive from blocking them. They're never the bottleneck.

## The student list

| Limit | Value | What happens beyond it |
|---|---|---|
| File size | 20 MB | Refused: "This file is larger than 20 MB…" |
| File types | `.csv` and `.xlsx` (also `.xlsm`, `.tsv`, `.txt`) | Old Excel `.xls` is refused: save it as `.xlsx` first |
| Sheets | The first sheet of a workbook | Other sheets are ignored |
| Excel's own row limit | 1,048,576 rows | Such a file is about 50 MB, over the 20 MB limit |
| Rows | about 130,000 (.csv) / 420,000 (.xlsx) in 20 MB | Refused as too large |
| Required columns | RA Number, Résumé Link | The file can't be used; the missing column is named |
| Columns Atlas reads | 10 (listed in the **Input fields** box on New screening) | Extra columns are ignored, with one warning each |
| Header row | Within the first 10 non-blank rows (a title row above it is fine) | The first row is taken as the header, and the missing columns are named |
| Text encodings | UTF-8 (with or without BOM), UTF-16, Windows-1252 | "The file's text couldn't be read…" |
| Separators | `,` `;` tab or `|` (detected) | |
| One cell (.csv) | up to 20 MB | |
| One cell (.xlsx) | 32,767 characters (Excel's own limit) | Excel cuts it |
| Skills / Hackathons in one row | 1,000 characters each | Cut to the first 1,000, with a warning naming the row. These go into the model's prompt, and a pasted essay would crowd out the résumé. |
| Duplicate RA numbers | The first row is kept | Later rows are skipped and listed |

**Speed and memory when loading** (measured):

| Rows | File | Check time | Engine memory at peak |
|---|---|---|---|
| 10,000 | .csv, 1.5 MB | 0.1 s | about 120 MB |
| 100,000 | .csv, 15 MB | 1.2 s | about 900 MB |
| 100,000 | .xlsx, 4.7 MB | 7 s | about 660 MB |
| 300,000 | .xlsx, 14 MB | 24 s | about 1.7 GB |

A full 20 MB .xlsx (about 420,000 rows) would need about **2.4 GB** for the check (an estimate, not measured). That's tight on an 8 GB laptop that is also running the model, which is why we recommend no more than 50,000 rows per file. A file that's been added but not confirmed stays in memory until it's confirmed or discarded, or Atlas restarts.

**Screens with very large screenings** (measured): Progress, Results, the filter preview and the department check all answer in under **0.4 s** with 90,000 students and under **2 s** with 300,000. Exporting 20,000 results takes under half a second.

## Résumés

| Limit | Value | What happens |
|---|---|---|
| Format | PDF | Anything else: "needs attention" (*The file isn't a PDF*) |
| Size | 20 MB | Bigger: "needs attention" (*larger than 20 MB*) |
| Pages read | the first 10 | Pages 11+ aren't read; the student is flagged |
| Long résumés | sections (projects, experience, skills…) are chosen to fit the model's window | Never cut to "the first N characters" |
| Scanned résumés (images, no text) | The installed app doesn't include text recognition (OCR) | "Needs attention": *This résumé is a scanned image…* |
| Links | Google Drive **file** links shared as "Anyone with the link", or any public web link to a PDF | Private files, Google Docs and folder links are listed with what the student must change |
| One download | gives up after 10 s to connect and 30 s without data | See *Slow internet* below |
| Google Drive limiting downloads | 2 retries, waiting up to 60 s each time | "Needs attention" (*Google Drive is limiting downloads*); **Retry failed** later |

## The AI model

| Limit | Value |
|---|---|
| Runs on | Ollama on this computer only. Nothing is sent to an online AI service. |
| Model window | Capped at 8,192 tokens, so a laptop can afford the memory |
| Answer length | 1,024 tokens, raised to 2,048 if an answer is cut short |
| Attempts per résumé | up to 3 tries to get a readable answer, and never more than 8 model calls |
| Time per model call | up to 5 minutes without an answer |
| Model test before a screening | up to 5 minutes; Atlas warns when it's slower than one résumé a minute |
| Model, criteria and cutoffs | Locked once a screening starts, so every student is judged the same way |

## Disk space and storage

| What | Size |
|---|---|
| Database | about 2.3–4 KB per student (47 MB for 20,000 students) |
| Backups of the database | the newest 3 copies, each the size of the database; deleting a screening replaces them, so no backup keeps a deleted screening |
| Résumé PDFs | deleted as soon as each one has been read; at most 2 on disk at a time |
| Log files | at most 25 MB (5 files of 5 MB); no résumé text in them |
| Free space needed | Atlas pauses below 200 MB free ("Disk is full") and continues by itself once 300 MB are free |

Everything lives in Atlas's own data folder (Settings → About). **Delete all data** removes it all, backups included.

## When things go wrong

Each of these was tested against the real engine. "Lost" means a student's finished work disappearing; "failed wrongly" means a student marked *needs attention* for a problem that wasn't theirs.

| What happens | What Atlas does | Lost | Failed wrongly | Who restarts it |
|---|---|---|---|---|
| Atlas or the computer is force-quit or loses power (5 times in one screening) | Pauses: "Atlas closed unexpectedly". Nobody is screened twice. | none | none | You: press **Resume** |
| Power cut while a 150,000-student list is being saved | All of the list is saved, or none of it | none | none | Add the file again if none was saved |
| Internet cut off | Pauses within a second: "No internet connection" | none | none | Atlas, when the internet is back |
| Wi-Fi dropping 13 times in a minute | Pauses and continues each time | none | none | Atlas |
| Connected but very slow (every answer takes 35 s) | After 5 downloads in a row time out: pauses ("Résumé downloads keep timing out…") and puts those 5 students back | none | none | You: press **Resume** |
| Ollama quits or crashes | Pauses: "Ollama isn't running" | none | none | Atlas, when Ollama is back |
| The model keeps failing (out of memory, broken answers) | After 5 résumés in a row: pauses ("The model keeps failing…") and puts those 5 students back. Takes about 20–30 s. | none | none | You: free memory, press **Resume** |
| The same unexpected error 5 times in a row | Pauses: "Atlas hit repeated errors" | none | 4 (marked retryable) | You: press **Resume** |
| Disk nearly full | Pauses below 200 MB free, before anything fails to save | none | none | Atlas, once 300 MB are free |
| Disk completely full anyway (filled by something else) | The pause can't be saved, but Atlas still shows it; it continues by itself once there's space | none | none | Atlas |
| Laptop asleep for a minute | Continues on waking | none | none | Atlas |
| Database file damaged (bad disk sector, sync tool) | Sets the damaged file aside, restores the newest good backup, and says so on the Welcome screen | screenings after that backup | none | Atlas; re-run those screenings |
| Database damaged and no backup yet | Sets it aside, starts empty, and says so | everything in the damaged file (kept aside) | none | You |
| A second copy of Atlas on the same data | The second copy refuses to start: "Another copy of Atlas is already open…" | none | none | Quit the other copy |

Backups are made when Atlas starts (at most once an hour) and whenever a screening completes.

Students who fail for their own reasons (a private link, not a PDF, a damaged file) are listed under **Needs attention** with what to do. **Retry failed** sends the temporary ones through again. Atlas never retries them by itself.

## Not tested yet

- Real Google Drive at the scale of thousands of downloads. Atlas spaces downloads to avoid being blocked, but Google's limits aren't published.
- A full 20 MB .xlsx of about 420,000 rows. The memory figure above is an estimate from the 300,000-row test.
- A real Windows laptop. The Windows times above are Atlas's planning figures, not measurements.
- Closing a MacBook's lid during a screening. The 60-second frozen-process test suggests it continues correctly.

## Re-running the measurements

The engine's own tests cover each failure above (`python -m unittest discover -s engine/tests -t .`); `engine/tests/test_worker.py`, `test_backup_lock.py` and `test_csv_loader.py` hold the ones added for these limits. The load and failure tests that produced the numbers above drive the real engine process with the in-repo stand-ins (`engine/tests/e2e_engine.py`, `engine/tests/stubs/`).
