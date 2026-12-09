# File Organizer

Sorts a messy folder (like Downloads) into clean subfolders by file type, in one command.

![Before and after](file_organizer_before_after.png)

## What it does
- Moves files into folders: Images, Documents, Spreadsheets, Videos, Archives, Installers, Other
- Never overwrites anything — duplicate names get a number added, like `report (1).pdf`
- Prints a summary of what moved where

## How to use
Needs Python 3, no extra installs.

```
python file_organizer.py "C:\Users\you\Downloads"
```

Tip: try it on a copy of a folder first.

## Example output
```
Archives      1 files
Documents     5 files
Images        4 files
Installers    2 files
Spreadsheets  2 files
Videos        2 files
Total moved:  16
```

Need a custom version (sort by date, by client name, etc.)? Feel free to reach out.
