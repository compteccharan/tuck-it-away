#trying out pathlib to see if my learning paid off.

from pathlib import Path

print(Path.cwd()) #this prints like the open folder path ig

print(Path.home()) # this is supposed to print like root dir of user

print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt"))

print(f"You can find me here: {Path(__file__).parent}!")

#for file_path in Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test").glob("*.txt"):
#    new_path = Path.cwd() / "trial.txt"
#    file_path.replace(new_path)

print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").stem)
print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").suffix)
print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").anchor)
print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").name)
print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").parent.parent.parent) #damn this is stackable and goes back the dirs'
# can i go like this ?
print(Path(r"C:\Users\shiva\Documents\CODEWORKS\sandbox-test\test.txt").parent / "tuck-it-away" / "trial.txt") #that worked :wow:

# can i access stuff with this hmm :thinking: i do see open thingy

loc=Path.cwd() / "trial.txt"
with loc.open("r") as f:
    data=f.read()
print("\n", data)

# even that works :0

print((Path.cwd() / "trial.txt").read_text())
print((Path.cwd() / "trial.txt").read_bytes())
#print((Path.cwd() / "trial.txt").write_text("\nWololo!")) i dont want to rewrite my file lol

#print((Path.cwd() / "trial.txt").with_stem())
#print((Path.cwd() / "trial.txt").with_name())
#print((Path.cwd() / "trial.txt").with_suffix())

#copy ehh
src= Path.cwd().parent / "sandbox-test/test.txt"

#src.copy(Path.cwd().with_name("testing.txt"))

#moving

dest = Path.cwd() / "testing.md"

if not dest.exists():
    src.replace(dest)

