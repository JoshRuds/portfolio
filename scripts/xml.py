from scripts import constants


def create_sitemap(env):
    print("Creating Sitemap")

    pages = [
        path.parent.relative_to(constants.DEST_PATH).as_posix()
        for path in constants.DEST_PATH.rglob("index.html")
        if path.is_file() and path.parent != constants.DEST_PATH
    ]

    if (constants.DEST_PATH / "index.html").is_file():
        pages.insert(0, "")

    template = env.get_template("sitemap.xml")
    sitemap = template.render(pages=pages)

    (constants.DEST_PATH / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    print("Finished Creating Sitemap")
