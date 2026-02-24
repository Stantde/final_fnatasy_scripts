"""
Search for image of fighter pixels, if found,return x, y
coordinate of pixel in the top left corner and dimensions of fighter
*note to self, do fighter pixel dimensions ever change?
Assume not. Icon will always be 15 x 15.

"""
from PIL import Image
FILENAME = "inBattleSoloBB.png"
FILENAME = "soloBBOnMultiScreens.png"
screenshot = Image.open(FILENAME)
target = Image.open("fighter.png")

sw, sh = screenshot.size
tw, th = target.size  # should be 15, 15

for y in range(sh - th + 1):
    for x in range(sw - tw + 1):
        block = screenshot.crop((x, y, x + tw, y + th))
        if list(block.getdata()) == list(target.getdata()):
            print(f"{x}, {y}")
            raise SystemExit

print("Not found!")
