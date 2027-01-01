# tuck-it-away

## What is this project ?

My downloads folder always turns into a mini garbage dump of random pdf's, installer exe's, screenshots, zip / rar archive files and duplicates like unit2(1).pdf notes. Everything ends up scattered, and trying to find anything with Windows's sloppy search takes forever.

Also I'm building this whole thing from scratch without AI to actually sharpen my Python instead of just prompting my way through it :0

## Thats why I am making

A Python CLI tool that sorts files into proper folders by extension, lets me preview the changes before it actually touches my files (--preview), and undo the last sort if i don't like how it turned out (--undo). I didnt want to run sketchy or dangerous commands and frick my pc, so I'm testing everything on a dummy downloads folder first and building it step by step. The whole point is to keep it safe, customizable and easy to use for anyone ( tho i wonder how CLI is easy for non programmers like my friends )

## What actually works rn (v2)

- scans a folder and groups files by extension
- only digs into subfolders (1 level) if u pass --deep, before it pulled my kali vm files and project readmes out of their folders 💀
- creates folders per extension (pdf/, png/, mp3/, or other/ if there's no extension) and moves files there
- skips files that are already sitting in their sorted folder so running it twice doesn't make folders inside folders ;)
- handles duplicate filenames by renaming them file(1).ext, file(2).ext instead of crashing or overwriting
- --preview shows a colored tree of what *would* move without actually moving anything
- --undo moves everything from the last sort back where it came from. every sort saves a changes.json log in the folder and undo reads it, then deletes it so u cant undo twice
- if a file went missing after sorting, undo just tells u which one and keeps going instead of crashing
- skips half downloaded files (.part, .crdownload, .tmp) and .ini files like desktop.ini so it doesnt move stuff thats still downloading
- bad path = "Enter a proper path" instead of a scary traceback, and locked windows folders like My Music get skipped instead of crashing

## How to run it

Only needs Python 3.9+ (everything uses built-in modules: pathlib, shutil, argparse, json, so nothing extra to install).

Install it from PyPI:

```bash
pip install tuck-it-away
```

Preview first without touching any files:

```bash
tuck-it-away C:/Users/yourname/Documents/test-downloads --preview
```

Actually sort it:

```bash
tuck-it-away C:/Users/yourname/Documents/test-downloads
```

Also grab files one subfolder deep:

```bash
tuck-it-away C:/Users/yourname/Documents/test-downloads --deep
```

Didn't like it? Undo the last sort:

```bash
tuck-it-away C:/Users/yourname/Documents/test-downloads --undo
```

Help menu:

```bash
tuck-it-away --help
```

Or run it straight from the source:

```bash
git clone https://github.com/compteccharan/tuck-it-away.git
cd tuck-it-away
python tuck_it_away/main.py C:/Users/yourname/Documents/test-downloads --preview
```

*(use the full path for now, relative paths like downloads still break if you run it from another folder, leaving that for future me lol. undo only goes back one sort, so still test on a copy folder first)*

## Stuff for future me

- fix relative paths
- real duplicate checking (size + hash instead of just filename)
- undo history for more than just the last sort (tried append mode and it glued two json lists together lol)
- only sort new files added after the last run
- a tkinter GUI :0 rooting for some tolerable ui

## PICTURES:

![](images/image1.png)

![](images/image2.png)

![](images/image3.png)

![](images/image4.png)

![](images/image5.png)

![](images/image6.png)

![](images/image7.png)

![](images/image8.png)

![](images/image9.png)

![](images/image10.png)

![](images/image11.png)

![](images/image12.png)

## LOGS:

- (23/12/26) Created a venv virtual environment and learnt how useful it is to keep global python installations and configurations safe and test in the virtual python environment by installing packages scoped to it.
- (23/12/26) Gonna learn pathlib module by realpython.com :0 [realpython.com/python-pathlib](https://realpython.com/python-pathlib/) I suffered as it was a real hassle to work with paths and i am gonna learn it right way and save me some headache lol
- (24/12/26) for today I plan to make use of a downloads folder that has ~10 files from my real download folder, navigate to it , open files and able to detect extensions and save their names to a list or something.
- (25/12/26) Merry Christmas , I didn't do anythin
- (26/12/26) since i got the paths into a single dictionary with list for values , i am gonna try to make folder with the extension as base and give name like for .png and .jpeg/jpg like Pictures and stuff and move the paths in the list to the new Location. ( wondering if i can use commands like terminal ones from python or if i have python modules to let me do that part)
- (27/12/26) i had settled with shutil for moving and handled rename for name collision and ensured folder name collision wont happen but now it makes folders inside folder when i execute the script more than once so i have to prevent that today and make sure the sorter only works if smth is out of place and for future me i want it to only sort the new files after the sorting date (idk how lol)
- (28/12/26) fixed the folder duplication bug by skipping already-sorted files, fought argparse for an hour (Namespace error nearly ended me lol) to give it its own cli command, and added --preview so you can preview before moving anything :0
- (28/12/26) shipped v0.1.0 to PyPI !!
- (29/12/26) added --deep cuz it was pulling my kali vm files and readmes out of their folders. bad paths now say enter a proper path and locked folders like My Music get skipped instead of crashing
- (30/12/26) started undo. every move now gets noted down as old path / new path in a list so i can reverse it later
- (31/12/26) saved that list to changes.json and got undo working. the log kept sorting itself into a json/ folder (changes(1) to changes(4) piled up lol), one missing file stopped the whole undo, and undo could run twice. fixed all 3. also learnt json writes \\ for every \ in paths
- (01/01/27) happy new year :0 empty sorts dont overwrite the undo log anymore, tried append mode for undo history and it glued two lists together so thats a future me problem. now it also skips half downloaded files
- (01/01/27) undo now cleans up the empty folders it left behind. first try it stored file paths instead of folders so it tried deleting the png folder again after it was already gone and crashed into the wrong error message lol. also made it survive a broken changes.json.

- I have discontinued testing.py and every code is written in main.py cuz its becoming an hassle to write and test in testing.py and then copying the final error free and motive accomplished version from testing.py to main.py and then modifying to fit variables in main.py and its structure. It was useful at v1 ship but v2 ship is a bit difficult when i have to write 2 logics b2b.