# What is this project ?

My downloads folder always turns into a mini garbage dump of random pdf's , installer exe's, screenshots, zip / rar archive files and duplicates like `unit2(1).pdf notes. Everything ends up scattered, and trying to find anything with Windows's sloppy search takes forever.

## Thats why I am making;

A Python CLI tool that sorts files into proper folders by extension, handles real duplicates verifying the size of file content and types ( I am yet to figure out what else can be used to identify file like maybe its metadata ?) , lets me have a preview of the sorted changes before it actually applies it to my files and undo things with smth like stored sessions. I didnt want to use a sketchy or run dangerous commands and frick my pc so I plan to do this in linux virtual box or I plan to use WSL ( I am yet to learn how that works ) and also prevent unwanted modifications to my important original files. The whole point is to keep it safe, customizable and easy to use for anyone ( tho i wonder how CLI is easy for non programmers like my friends )

## PS:

- I dont plan to keep this unstructured mess of a readme , it was me pouring my thoughts out to make a problem definition / statement of sorts. 

- I plan to make GUI and stuff , but yet to learn specifically how to do the tinkter module i found in python :0 rooting for some tolerable ui

## LOGS:

- (23/12/26) Created a venv virtual environment and learnt how useful it is to keep global python installations and configurations safe and test in the virtual python environment by installing packages scoped to it.

- (23/12/26) Gonna learn pathlib module by realpython.com :0 https://realpython.com/python-pathlib/
I suffered as it was a real hassle to work with paths and i am gonna learn it right way and save me some headache lol

- (24/12/26) for today I plan to make use of a downloads folder that has ~10 files from my real download folder, navigate to it , open files and able to detect extensions and save their names to a list or something.

- (25/12/26) Merry Christmas , I didn't do anythin

- (26/12/26) since i got the paths into a single dictionary with list for values , i am gonna try to make folder with the extension as base and give name like for .png and .jpeg/jpg like Pictures and stuff and move the paths in the list to the new Location. ( wondering if i can use commands like terminal ones from python or if i have python modules to let me do that part)

- (27/12/26) i had settled with shutil for moving and handled rename for name collision and ensured folder name collision wont happen but now it makes folders inside folder when i execute the script more than once so i have to prevent that today and make sure the sorter only works if smth is out of place and for future me i want it to only sort the new files after the sorting date (idk how lol)