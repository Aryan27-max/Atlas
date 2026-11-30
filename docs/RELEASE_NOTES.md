# Atlas 0.3.1

Atlas screens student résumés on your own computer. You give it the student list (Excel or CSV), describe who you're looking for, and an AI model running on the same computer (through Ollama) reads each résumé and sorts the students into **Shortlisted**, **Cutoff** and **Rejected**, with the reasons. Nothing about the students is sent to an online AI service.

## Downloads

| Your computer | File |
|---|---|
| Windows 10 or 11 (64-bit) | `Atlas-Setup-0.3.1-x64.exe` |
| Mac with Apple silicon (M1 or later) | `Atlas-0.3.1-arm64.dmg` |
| Mac with an Intel processor | `Atlas-0.3.1-x64.dmg` |

Not sure which Mac you have? Apple menu → **About This Mac**: "Chip: Apple M…" means Apple silicon.

`SHA256SUMS.txt` lists each file's SHA-256 checksum, so IT can check a download is complete and unchanged.

## Installing

Follow **INSTALL.md**, attached to this release. In short:
1. **Install Ollama** from ollama.com/download.
2. **Install Atlas.** This version isn't code-signed yet, so your computer warns you the first time:
   - **Windows:** "Windows protected your PC": click **More info**, then **Run anyway**.
   - **Mac:** open Atlas once, then go to **System Settings → Privacy & Security → Open Anyway**.
3. **Open Atlas.** It shows a "hello" screen while it starts. Then Welcome tells you what Ollama needs, with one button for each step.

**Smart App Control.** On a Windows 11 PC with Smart App Control switched on, the installer may be blocked with no "Run anyway". Ask your IT contact; a signed version of Atlas is the lasting fix.

## New in 0.3.1
This release makes long screenings safer. Each change comes from testing what happens when things go wrong in the middle of a screening.
- **The AI model keeps failing:** if the model fails on five résumés in a row (usually because the computer is short of memory), Atlas now pauses and puts those students back in the queue. Before, it marked every remaining student as failed. Quit other large apps, then press **Resume**.
- **Very slow internet:** if five résumé downloads in a row time out, Atlas pauses and puts those students back, instead of marking them failed one by one. Press **Resume** when the connection is better.
- **Disk nearly full:** Atlas pauses with "Disk is full" when less than 200 MB is free, before anything can fail to save, and carries on by itself once you free some space. Before, the screening could look as if it was still running.
- **Backups:** Atlas keeps backup copies of its data (the newest three), checks its data every time it starts, and puts back the latest backup if the data was damaged. Deleting a screening also removes it from the backups.
- **One copy at a time:** a second copy of Atlas can't start while one is open. It says so, instead of the two interfering with each other.
- **Long cells in the student list:** a very long cell no longer gets the whole file refused. Skills and hackathons longer than 1,000 characters are shortened, with a warning.

## Everything in Atlas
- **Input fields and department filter** (0.3.0): the New screening screen lists every column Atlas reads; departments are typed and checked against the student list.
- **Student lists:** Excel (.xlsx) and CSV student lists, checked before anything is saved.
- **Private scoring:** résumés are downloaded and scored by a local AI model, with names, emails, phone numbers and RA numbers kept from the model.
- **Results:** live cutoffs, a minimum number to shortlist, and moving students between groups by hand, with a note.
- **Long screenings:** a long screening pauses by itself if the internet or Ollama drops, and carries on where it stopped. You can also close Atlas and reopen it.
- **Export:** to a CSV that opens correctly in Excel.
- **Look and feel:** light and dark themes; the Atlas app icon and start-up screen.

## Known limitations
- **Unsigned:** the first-launch warnings described above.
- **Speed:** on a laptop without a suitable graphics chip, each résumé takes about 2–3 minutes, so 200 students is an overnight job. On a recent Mac or a laptop with a graphics card, up to 1,000 students fit in an overnight screening.
- **List size:** the student list can be up to 20 MB (about 130,000 rows as CSV). We recommend no more than 50,000 rows per file.
- **Scanned résumés:** these (images, not text) are listed under **Needs attention** for a person to read.
- **Ollama:** it is installed separately. Atlas finds and starts it, but never installs it.
