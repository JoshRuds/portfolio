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


def render_project(fn: str, projects) -> str:
    raw_title, meta = get_metadata(fn)

    projects.append(
        {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta["tags"],
        }
    )

    rendered = project_template.render(meta)

    path = constants.DEST_PROJECTS_PATH / raw_title / "index.html"

    path.parent.mkdir(parents=True)

    with open(path, "w") as f:
        f.write(rendered)

    return "projects/" + raw_title


def render_blog(fn: str, blogs) -> str:
    raw_title, meta = get_metadata(fn)

    blogs.append(
        {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta["tags"],
        }
    )

    rendered = blog_template.render(meta)

    path = constants.DEST_BLOGS_PATH / raw_title / "index.html"

    path.parent.mkdir(parents=True)

    with open(path, "w") as f:
        f.write(rendered)

    return "blogs/" + raw_title


def render(env: jinja.Environment) -> list[str]:
    print("Rendering Content")

    global blog_template
    global project_template
    blog_template = env.get_template("blog.html")
    project_template = env.get_template("project.html")

    res = []
    projects = []
    blogs = []

    for fn in os.listdir(constants.CONTENT_PATH):
        if fn.endswith(constants.BLOGS_SUFFIX):
            print(f"Rendering blog `{fn}`")
            res.append(render_blog(fn, blogs))
        elif fn.endswith(constants.PROJECT_SUFFIX):
            print(f"Rendering project `{fn}`")
            res.append(render_project(fn, projects))
        else:
            print(f"Skipping `{fn}`")

    print("Finished Content Rendering")

    env.globals["projects"] = projects
    env.globals["blogs"] = blogs

    return res
