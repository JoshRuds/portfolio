print("Loading Imports")

import datetime
import glob
import os
import re
import shutil as sh
from pathlib import Path

import jinja2 as jinja

from scripts import constants, content, icons, xml

print("Starting Jinja")
env = jinja.Environment(loader=jinja.FileSystemLoader("templates"))
env.globals["current_year"] = datetime.datetime.now().year


def copy_and_render(src, dst):
    src = Path(src)
    dst = Path(dst)

    if src.suffix in (".html", ".xml"):
        template = env.from_string(src.read_text(encoding="utf-8"))
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(template.render(), encoding="utf-8")
    else:
        sh.copy2(src, dst)


print("Deploying Portfolio")

print("Deleting", constants.DEST_PATH)
if os.path.exists(constants.DEST_PATH):
    sh.rmtree(constants.DEST_PATH)

constants.DEST_PATH.mkdir(parents=True)

icons.create_ico()

if constants.CONTENT:
    content.render(env)

print("Copying Plain", constants.SRC_PATH, "To", constants.DEST_PATH)
sh.copytree(
    constants.SRC_PATH,
    constants.DEST_PATH,
    copy_function=copy_and_render,
    dirs_exist_ok=True,
)

print("Adding Back To Top Links")
for file in glob.glob(
    os.path.join(constants.DEST_PATH, "**", "*.html"), recursive=True
):
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()

    content = re.sub(
        r"<body(?![^>]*\bid=)([^>]*)>",
        r'<body id="top"\1>',
        content,
        flags=re.IGNORECASE,
    )

    with open(file, "w", encoding="utf-8") as f:
        f.write(content)

xml.create_sitemap(env)

print("Finished Deploying Portfolio")
