import os

import jinja2 as jinja
import markdown

from scripts import constants


def get_metadata(file_name: str) -> tuple[str, dict[str, str]]:
    result = {}

    title, _ext = file_name.split(".", 1)
    raw_title = title
    title = title.replace("-", " ").replace("_", " ").title()

    result["title"] = title

    with open(constants.CONTENT_PATH / file_name, "r") as f:
        data = f.read()

    _empty, metadata, md_content = data.split("===meta", 2)

    for line in metadata.splitlines():
        line = line.strip()

        if line == "":
            continue

        key, value = line.split("=", 1)

        result[key] = value

    html_content = markdown.markdown(
        md_content, extensions=["fenced_code", "tables"], output_format="html"
    )

    result["content"] = html_content

    return raw_title, result


def render_with_template(
    file_name: str, template: jinja.Template, folder: constants.Path
):
    raw_title, meta = get_metadata(file_name)
    rendered = template.render(meta)

    path = folder / raw_title / "index.html"

    path.parent.mkdir(parents=True)

    with open(path, "w") as f:
        f.write(rendered)


def render():
    print("Rendering Content")

    loader = jinja.FileSystemLoader("templates")

    env = jinja.Environment(loader=loader)

    blog_template = env.get_template("blog.html")
    project_template = env.get_template("project.html")

    for fn in os.listdir(constants.CONTENT_PATH):
        if fn.endswith(constants.BLOGS_SUFFIX):
            print(f"Rendering blog `{fn}`")
            render_with_template(fn, blog_template, constants.DEST_BLOGS_PATH)
        elif fn.endswith(constants.PROJECT_SUFFIX):
            print(f"Rendering project `{fn}`")
            render_with_template(fn, project_template, constants.DEST_PROJECTS_PATH)
        else:
            print(f"Skipping `{fn}`")

    print("Finished Content Rendering")
