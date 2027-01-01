from pathlib import Path
import argparse
import shutil
import sys
import json

class Sorter:
    @staticmethod
    def sortfiles(path,extension_dictionary,preview,deep,backup):
        Dir_Color= "\033[1;38;5;108m"
        File_Color= "\033[38;5;223m"
        End_Color= "\033[0m"
        Line_Color= "\033[38;5;240m"
        ignore_list=['.part','.crdownload','.tmp','.ini'] #files that needs to be ignored like configuration files and incomplete downloads ( it moved my movie.part file so learnt my lesson )
        for fp2 in path.iterdir():
            if fp2.is_file() and not fp2.name=='changes.json' and fp2.suffix.lower() not in ignore_list: #condition to check so i dont actually move the changes.json file into a dir again
                ext=fp2.suffix.lower()
                if ext in extension_dictionary.keys():
                    extension_dictionary[ext].append(fp2)
                else:
                    extension_dictionary[ext]=[fp2]
            if fp2.is_dir() and deep:
                try:
                    for fp3 in fp2.iterdir():
                        if fp3.is_file() and not fp3.name=='changes.json' and fp3.suffix.lower() not in ignore_list:  #same condition check so i dont actually move the changes.json file from a subdirectory into a dir again
                        # to the existing code i am gonna try to add if condition to put them in folders of their extensions ig or a for loop modification
                            ext=fp3.suffix.lower()
                            if ext in extension_dictionary.keys():
                                extension_dictionary[ext].append(fp3)
                            else:
                                extension_dictionary[ext]=[fp3]
                except PermissionError:
                    print(File_Color+ fp2.name +End_Color)
                    print("\033[1;38;5;209m"+"Could not access one or more files in the Dir"+"\033[0m")
        for ext, files in extension_dictionary.items(): 
            target_folder = path / (ext.lstrip(".") or "other")
            if preview:
                printed=False
            else:    
                target_folder.mkdir(exist_ok=True)  # makes directory
            for file_path in files:
                collide=0
                if file_path.parent == target_folder:
                    continue # now i can skip the files that are already in sorted folder ;)
                if preview and not printed:
                    #adding color to make it poppppp - thinking of purple
                    print(Dir_Color+target_folder.name + "/" + End_Color) # code to just directories that are only to be sorted .
                    printed=True
                dest= target_folder / file_path.name
                while dest.exists():
                    collide +=1
                    new_path=file_path.stem + f"({collide})" + file_path.suffix
                    dest=target_folder / new_path
                if preview:
                    print(Line_Color+"|--"+End_Color+" " + File_Color +dest.name+ End_Color) # code to just show how it looks
                else:
                    #print(File_Color+"from path" ,file_path , End_Color)
                    #print(File_Color,"to path" , dest,End_Color)
                    backup.append({"old":str(file_path),"new":str(dest)})
                    shutil.move(file_path, dest) #moves file
        if preview:
            print("\033[1;38;5;209m"+"Potential Changes displayed successfully"+"\033[0m")
        else:
            if backup:
                print("\033[1;38;5;209m"+"Sorting Completed !!"+"\033[0m")
            else:
                print("\033[1;38;5;209m"+"Nothing to sort!!"+"\033[0m")
    @staticmethod 
    def undosort(path): #defined the func to do the un sort
        #print(path) # test if path is recieved good
        #now to find the changes.json that gets stored in the path
        fp= path/ "changes.json" #locate the file sort places in the directory
        #print(fp) #verify file path
        #now to read the file
        delete_set=set() #created a set to store paths of folders that were made using mkdir while sorting
        try: #closign with try so i can handle nasty file deleted or moved or just not present 
            with open(fp,'r') as f: #readin the file 
                for data in json.load(f):
                    #for key in data: #so i have to now read the dictionary and get the old and new paths
                        #print(key, data[key])
                    try:
                        shutil.move(data['new'],data['old']) #moving th-em in reverse old -> new 
                        delete_set.add(Path(data['new']).parent) #storing the folder names to the set , to avoid storing duplicate names for 10 png files in png folder
                    except FileNotFoundError:
                        print("\033[1;38;5;209m"+"File is either moved or deleted\n",data['new']+"\033[0m")
                    except PermissionError:
                        print("\033[1;38;5;209m"+"Could not access one or more files in the directory:\n",data['new'] +"\033[0m")
            fp.unlink() #._delete() worked but it failed if changes.json was deleted by me ,so i am using a safer version unlink()
            for rm_path in delete_set: #iterating through folder paths
                #print(rm_path) #debug
                try:
                    rm_path.rmdir() #deleting a folder only if it is empty which is why its out of the for loop that undoes the file
                except OSError: #this was the specific error but still it worked even if i let FileNotFoundError to handle but that skips other folders that can deleted
                    print("\033[1;38;5;209m"+"The folder ",rm_path,"is not empty to perform delete operation"+"\033[0m")
        except json.decoder.JSONDecodeError: #error that is thrown if user modifies the json file by typing or overwriting in which i get bad paths and data
            print("\033[1;38;5;209m"+"The changes.json file was illegaly modified and cannot restore data due to data inconsitency"+"\033[0m")
        except FileNotFoundError:
            print("\033[1;38;5;209m"+"Cannot Perform Undo. No changes has been found in the directory"+"\033[0m")

def main():
    parser= argparse.ArgumentParser(prog="tuck-it-away",description="this script takes 1 argument 'path' and sorts all the files of a parent folder into subfolders of their appropriate extensions like png, txt , and mp3.")
    parser.add_argument("path",help="what directory u want to sort - enter the full path like C:/Users/....") #breaks when i tried to enter relative path like downloads when lauching from subfolder or  parent folder... (idk how to fix so later !)
    parser.add_argument("--preview", action="store_true",help=" just check how things will change without doing the actual sorting") # plan to give users a preview of how they get stored after sorting before the changes are actually done (yet to research how to make a follow up to execute the sorting if the user feels the preview is acceptable _0)
    #29/12, earlier it always dug into every subfolder and pulled out stuff like my kali vm files and readmes from project folders (and saw my password.csv lol) , now it only does that if u pass --deep
    parser.add_argument("--deep",action="store_true",help="fetches files one subfolder level deep from the specified path like /folder/file.ext can be accessed")
    #adding command for undo 
    parser.add_argument("--undo",action="store_true",help="Pass this along with path if you want to undo the changes done in the directory ( it wont affect new files thate appeared after the previous sort)")
    #made a specific command for the terminals ig 
    args=parser.parse_args() #i am extracting the arguments out of the passed one since i got Namespace wierdo instead of clean path
    path=Path(args.path) # i am taking just the clean path as string using the . operation here now cuz of that error and now convertin right back to a Path type so i can reduce typing Path(path) everywhere
    preview= args.preview #store a boolean value to decide if the user just wanna see the changes or perform the changes
    deep=args.deep #true or false , if true it also grabs files one folder inside the path (not deeper than that yet)
    undo=args.undo # flag so the undo code runs and the move code wont run ( same for prev )
    #print(preview)
    #print(path)
    if path.is_dir():
        print("\033[1;38;5;214m"+"Yokoso ! Welcome to the amazing filesorter with going back for just the recent sort :)\n"+"\033[0m")
        extension_dictionary={}
        backup=[]
        if not undo:
            Sorter.sortfiles(path,extension_dictionary,preview,deep,backup) # aditionally passing the preview so i can control the changes
        #trying out undo
            if not preview:# i can only undo when changes are made so its when its not in prev mode
                #i have to store this data and after askin around in hack club slack they recommended "json" which is supposedly useful for this
                #i plan to store changes as a file to the path that was passed and check the same path for undoing changes so i need to read and write files ( i can use open)
                if backup:
                    with open(path/"changes.json","w") as f:
                        json.dump(backup,f) #since the test worked and i stored a list with a dictionary innit i am gonna store every content of backup list innit
                #i am thinking it will call its own func like this
                #Sorter.undosort()
        else:
            Sorter.undosort(path) #call the func to handle it
    else:
        print("\033[1;38;5;209m"+"Enter a proper path"+"\033[0m")
        sys.exit(1) #i am closin it without a good path , nothing goin in 
    #run the sorter method, idk how objects work but i think i can call it with the class name

if __name__ == "__main__":
    main()
