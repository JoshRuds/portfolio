import os
import shutil as sh

from scripts import constants, content

print("Deploying Portfolio")

print("Deleting", constants.DEST_PATH)
if os.path.exists(constants.DEST_PATH):
    sh.rmtree(constants.DEST_PATH)

print("Copying Plain", constants.SRC_PATH, "To", constants.DEST_PATH)
sh.copytree(constants.SRC_PATH, constants.DEST_PATH)

if constants.CONTENT:
    content.render()

print("Finished Deploying Portfolio")
