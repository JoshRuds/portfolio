import shutil as sh
import os

SRC_PATH = "src"
DEST_PATH = "dest"
BLOGS = False

print("Deploying Portfolio")

print("Deleting dest/")
if os.path.exists("dest"): os.rmdir("dest")

print("Creating dest/")
os.mkdir("dest")

print("Copying Plain src/")
sh.copyfile("src/index.html", "dest/index.html")
