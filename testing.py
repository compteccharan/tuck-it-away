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
# # navigation to sandbox downloads folder and checking it exists is successfull
# print(downloads)
# print(downloads.exists())

# #now i identify the types of file extensions that live inside it

# for fp1 in downloads.glob("*.png"): # so now i have printed all the .png ending files
#     print(fp1)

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
#since i have this dictionary i need to have a folder for each logical extension in them and learn to move files

#moving a file test!
#figured out its much cleaner to use shutil instead of pathlib's replace so i am gonna brb after learning shutil "move"

#i have to remove the dot from this extension cuz rn it print .png so i plan to use a split or smth like strip ?
# print(ext.replace(".",""), len(ext), ext)  # these remove the dot but just temproary so i have to store it back or use a new variable
# print(ext.lstrip("."), len(ext), ext)

# for ext,name in extension_dictionary.items():
#     print(ext.replace(".",""), name) 

#making a test file and moving it to test directory 
# ext="txt"
# move_to_test = Path.cwd() / "text_files"
# move_to_test.mkdir(exist_ok=True) 
# shutil.move("test.txt", move_to_test / "test.txt")
#it errors if the folder already exists so uh i need to ensure it wont keep making folder if it exists 

#soln was to pass exist_ok=True which skips if dir exists
# for ext, path_as_string in extension_dictionary.items():    
#     move_to_test = Path.cwd() / ext.lstrip(".")
#     move_to_test.mkdir(exist_ok=True)
#     for path in path_as_string:
#         collide=0
#         dest= move_to_test / path.name
#         print(dest)
#         while dest.exists():
#             print('file already exists') # i can filter out the error case now to rename it 
#             collide +=1
#             new_path=path.stem + f"({collide})" + path.suffix
#             dest=move_to_test / new_path
#         shutil.move(path,dest)  #i pass source as the filename.ext and destination as folder so move_to_test variable 
    #error-  looks like just paths aint enoough i need to give the filename.ext also

#i made it work but it crashes when more than 1 file with same name exists so i gotta do what i have to ( in future i plan to try like if everything like creation date , bytes sizes , names , everything matches and they are copies we allow replace)
# i think i will do rename to (1) (2) and so on ig for now ( done )

#the sorting works fine but i just ran it like 3 times and it keep making new folders inside the folders like /png/png/png lmao
#so how do i save the state of a folder 'saying like I am sorted' or smth to my app until a new file is added and it changes the structure
# I was thinkin of a file like status.txt where i write smth like "True" so the file reads and executes only if False , but who will update the false status and uhh who will make sure when i try to sort again it doesnt make subfolder of same category ....

# i guess this is what i will fix for the night of 27/12

# i am trying to check like if a file already is in a folder like png , txt or smth we dont touch it 

# for ext, path_as_string in extension_dictionary.items():    
#     move_to_test = Path.cwd() / ext.lstrip(".")
#     move_to_test.mkdir(exist_ok=True)
#     for path in path_as_string:
#         collide=0
#         if path.parent == move_to_test:
#             continue
#         dest= move_to_test / path.name
#         print(dest)
#         while dest.exists():
#             print('file already exists') # i can filter out the error case now to rename it 
#             collide +=1
#             new_path=path.stem + f"({collide})" + path.suffix
#             dest=move_to_test / new_path
#         shutil.move(path,dest)

parser= argparse.ArgumentParser(prog="testing",description="this script takes 1 argument 'path' and sorts all the files of a parent folder into subfolders of their appropriate extensions like png, txt , and mp3.")
parser.add_argument("path",help="what directory u want to sort")
parser.add_argument("--p", action="store_true",help="enter a proper path for windows lol")

args=parser.parse_args()
print(args)

#testing ansi color code thingy - suggestion from renan :0

print("\033[36m"+"Hi This is a test of color in terminal"+"\033[0m") #thats so cool 

#i am gonna save the color codes in a var since its a string technically
Dir_Color= "\033[36m"
End_Color= "\033[0m"

print(Dir_Color + "This uses the ansi color codes that i save in variables" + End_Color) #gorgeous 
