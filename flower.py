#create a class flower(name) add the attributes petalcolor at runtime. if the flower has the attribute petalcolor then display '<petalcolor> <name>'else display 'unknown flower'

class Flower:
    def __init__(self, name):
        self.name = name

# Create a flower object
name = input("Enter flower name: ")
f = Flower(name)


color = input("Enter petal color (press Enter if unknown): ")

if color:
    f.petalcolor = color   

# Check and display result
if hasattr(f, 'petalcolor'):
    print(f"{f.petalcolor} {f.name}")
else:
    print("unknown flower")
