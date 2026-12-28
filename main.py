from pathlib import Path
import argparse
import shutil
import sys

class Sorter:
    @staticmethod
    def sortfiles(path,extension_dictionary):
        count1=1
        for fp2 in path.iterdir():
            if fp2.is_file():
                #print( count1 , fp2.name, fp2.suffix , fp2.stem) commented out my debug lines for ship 1
                ext=fp2.suffix.lower()
                if ext in extension_dictionary.keys():
                    extension_dictionary[ext].append(fp2)
                else:
                    extension_dictionary[ext]=[fp2]
                count1+=1
            if fp2.is_dir():
                #print(count1 ,fp2.name)
                count1+=1
                for fp3 in fp2.iterdir():
                    if fp3.is_file(): 
                        #print( " from folder" ,fp3.name, fp3.suffix , fp3.stem)
                    # to the existing code i am gonna try to add if condition to put them in folders of their extensions ig or a for loop modification
                        ext=fp3.suffix.lower()
                        if ext in extension_dictionary.keys():
                            extension_dictionary[ext].append(fp3)
                        else:
                            extension_dictionary[ext]=[fp3]
        for ext, path_as_string in extension_dictionary.items():    
            move_to_test = path / (ext.lstrip(".") or "other")
            move_to_test.mkdir(exist_ok=True)
            for file_path in path_as_string:
                collide=0
                if file_path.parent == move_to_test:
                    print("ignored- already sorted")
                    continue # now i can skip the files that are already in sorted folder ;)
                dest= move_to_test / file_path.name
                print(dest)
                while dest.exists():
                    print('file already exists') # i can filter out the error case now to rename it 
                    collide +=1
                    new_path=file_path.stem + f"({collide})" + file_path.suffix
                    dest=move_to_test / new_path
                shutil.move(file_path, dest)

class Main:
    parser= argparse.ArgumentParser(prog="testing",description="this script takes 1 argument 'path' and sorts all the files of a parent folder into subfolders of their appropriate extensions like png, txt , and mp3.")
    parser.add_argument("path",help="what directory u want to sort - enter the full path liek C:/Users/....") #breaks when i tried to enter relative path like downloads when lauching from subfolder or  parent folder... (idk how to fix so later !)
    parser.add_argument("--p", action="store_true",help="enter a proper path for windows lol") 
    #made a specific command for the terminals ig 
    args=parser.parse_args() #i am extracting the arguments out of the passed one since i got Namespace wierdo instead of clean path
    path=args.path # i am taking just the clean path as string using the . operation here now cuz of that error
    print("Yokoso ! Welcome to the amazing one in a lifetime filesorter with no going back :)")
    extension_dictionary={}
    Sorter.sortfiles(Path(path),extension_dictionary)
    #run the sorter method, idk how objects work but i think i can call it with the class name