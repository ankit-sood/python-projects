from jinja2 import Environment, FileSystemLoader


def render_resume(resume):
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("resume_template.md")
    content = template.render(**resume.model_dump())
    return content