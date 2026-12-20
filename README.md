LOGICFAST DAY 3 - PYTHON FILE ORGANIZER

PROJECT OVERVIEW

This project is a Python script that automatically sorts files into different folders based on their file types.

WHAT THE SCRIPT DOES

1. Reads files from the sample_files folder.
2. Sorts them into Documents, Images, Data and Other folders.
3. Renames files by removing unnecessary spaces, Copy, FINAL and duplicate-number labels.
4. Converts filenames and extensions to lowercase.
5. Copies files without deleting the originals.
6. Handles files with similar names by adding numbers such as -1 and -2.
7. Records the results in automation_log.txt.

SAFETY

The script has a dry-run option that allows users to preview changes before running the automation.

It also asks for confirmation before copying files. Original files are never deleted, and existing files are not overwritten with different content.

TEST RESULTS

15 sample files were used.

The first run successfully copied all 15 files into their correct folders.

The second run detected that the files had already been copied and skipped them instead of creating duplicates.

The filename collision test also worked correctly. Files with matching cleaned names were given different filenames to prevent overwriting.

Both runs were recorded in the automation log.

CONCLUSION

The script successfully organized the files, kept the original files safe and handled repeated runs without creating duplicates.