# #trying out pathlib to see if my learning paid off
from pathlib import Path
import argparse
import shutil

# print(Path.cwd()) #this prints like the open folder path ig

# print(Path.home()) # this is supposed to print like root dir of user

# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt"))

# print(f"You can find me here: {Path(__file__).parent}!")

# #for file_path in Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test").glob("*.txt"):
# #    new_path = Path.cwd() / "trial.txt"
# #    file_path.replace(new_path)

# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").stem)
# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").suffix)
# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").anchor)
# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").name)
# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").parent.parent.parent) #damn this is stackable and goes back the dirs'
# # can i go like this ?
# print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").parent / "tuck-it-away" / "trial.txt") #that worked :wow:

# # can i access stuff with this hmm :thinking: i do see open thingy

# loc=Path.cwd() / "trial.txt"
# with loc.open("r") as f:
#     data=f.read()
# print("\n", data)

# # even that works :0

# print((Path.cwd() / "trial.txt").read_text())
# print((Path.cwd() / "trial.txt").read_bytes())
# #print((Path.cwd() / "trial.txt").write_text("\nWololo!")) i dont want to rewrite my file lol

# #print((Path.cwd() / "trial.txt").with_stem())
# #print((Path.cwd() / "trial.txt").with_name())
# #print((Path.cwd() / "trial.txt").with_suffix())

# #copy ehh
# src= Path.cwd().parent / "sandbox-test/test.txt"

# #src.copy(Path.cwd().with_name("testing.txt"))

# #moving

# dest = Path.cwd() / "testing.md"

# if not dest.exists():
#     src.replace(dest)

#accessing temproary downloads folder

downloads= Path.home() / "Documents/downloads"
# navigation to sandbox downloads folder and checking it exists is successfull
print(downloads)
print(downloads.exists())

#now i identify the types of file extensions that live inside it

for fp1 in downloads.glob("*.png"): # so now i have printed all the .png ending files
    print(fp1)

# i can do this loop over and over to get all types of extensions but its waste of time 
# #how can i find just the .extensions that really exist in the folder so I can save time hmm ( time to read )
# count = 1
# for fp2 in downloads.iterdir():
#     # iterdir () gives a iter item that i can loop over to get all files .
#     if fp2.suffix in (".exe",".pdf",".png",".jpg",".txt",".docx",".doc",".mp3",".eml"): # i cant hard code these extensions for they can be any hmm
#         if fp2.exists():
#             print( count , fp2.name, fp2.suffix , fp2.stem)
#             count+=1
# now i made it show name.ext , ext, and its filename
#even folders that have a folder_name.ext also is printed like `old.stuff .stuff old`
# adding a if to check the extensions worked until i make another folder with name `pictures.png` which is printed even if its a folder _-

# i found is_file()  and is_dir() to save me from it displaying everything so i am gonna try it out 
count1=1
# for fp2 in downloads.iterdir():
#     # iterdir () gives a iter item that i can loop over to get all files .
#     if fp2.is_file():
#             print( count1 , fp2.name, fp2.suffix , fp2.stem)
#             count1+=1
#     if fp2.is_dir():
#         print(count1 ,fp2.name)
#         count1+=1
#         for fp3 in fp2.iterdir():
#             if fp3.is_file():
#                 print( " from folder" ,fp3.name, fp3.suffix , fp3.stem)

#testing if it can read contents present inside folders too ;-0
#anddd it does read which we can make happen with the above is_dir() and use path on it



#well now (26-12-26) what a fancy number indeed
#I am planning to work on categorising the files by grouping them under a common extension

extension_dictionary = {} #i am thinking of storing like extension: name1 , name 2 ... paths as a list .
for fp2 in downloads.iterdir():
    if fp2.is_file():
            print( count1 , fp2.name, fp2.suffix , fp2.stem)
            ext=fp2.suffix.lower()
            if ext in extension_dictionary.keys():
                extension_dictionary[fp2.suffix].append(Path(fp2))
            else:
                extension_dictionary[fp2.suffix]=[Path(fp2)]
            count1+=1
    if fp2.is_dir():
        print(count1 ,fp2.name)
        count1+=1
        for fp3 in fp2.iterdir():
            if fp3.is_file(): 
                print( " from folder" ,fp3.name, fp3.suffix , fp3.stem)
                # to the existing code i am gonna try to add if condition to put them in folders of their extensions ig or a for loop modification
                ext=fp3.suffix.lower()
                if ext in extension_dictionary.keys():
                    extension_dictionary[fp3.suffix].append(Path(fp3))
                else:
                    extension_dictionary[fp3.suffix]=[Path(fp3)]
for k in extension_dictionary.keys():
    for j in extension_dictionary[k]:
        print(j,end ="\n")

#now uh let me try to put them in a folder , but i need to make a folder for the name of the extension and move them based on the paths i have stored in my dictionary ig 

