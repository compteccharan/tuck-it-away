from pathlib import Path
import argparse
import sys

class Sorter:
    def listfiles(path,extension_dictionary):
        count1=1
        for fp2 in path.iterdir():
            if fp2.is_file():
                print( count1 , fp2.name, fp2.suffix , fp2.stem)
                ext=fp2.suffix.lower()
                if ext in extension_dictionary.keys():
                    extension_dictionary[ext].append(fp2)
                else:
                    extension_dictionary[ext]=[fp2]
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
                        extension_dictionary[ext].append(fp3)
                    else:
                        extension_dictionary[ext]=[fp3]
        for k in extension_dictionary.keys():
            for j in extension_dictionary[k]:
                print(j,end ="\n")

class Main:
    print("Main class")
    path=sys.argv[1]
    extension_dictionary={}
    Sorter.listfiles(Path(path),extension_dictionary)
    #run the sorter method, idk how objects work but i think i can call it with the class name