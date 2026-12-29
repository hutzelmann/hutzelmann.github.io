#!/usr/bin/env python3
"""Build the page into _site/ from the list of public repositories.

    gh repo list hutzelmann --visibility public --limit 200 \
      --json name,description,homepageUrl > repos.json
    curl -fsS https://raw.githubusercontent.com/hutzelmann/hutzelmann/main/README.md > profile.md
    python3 build.py repos.json profile.md

The banners follow the order of the project links on the profile page; a
repository not linked there comes at the end.

Every repository gets a banner unless it is listed in LEFT_OUT. One without a
picture in img/ gets a placeholder made from its name, so none can go missing.
"""
import html
import json
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE / "_site"
USER = "hutzelmann"
LEFT_OUT = {USER, f"{USER}.github.io", "klee", "TargetedSearchStandalone", "opt-delete",
            "bitcode-kaleidoscope"}
AT_LEAST = 10  # a shorter list from GitHub is a mistake
UNLINKED = 2  # more known projects than this missing on the profile is a mistake

# Short lines, taken from the repository descriptions and the profile README.
LINE = {
    "thesis-proposal-skills": "Write a convincing thesis proposal with support from AI",
    "difftych": "See what changed between two PDFs, and what only moved",
    "sectile": "See every page of a PDF at once, under its chapter headings",
    "compact-latex-article": "Minimal LaTeX document class for clean, compact articles",
    "exam-countdown": "A full-screen exam timer, readable from the back row",
    "BeamerThemeEsplanade": "A LaTeX Beamer theme that follows the design manual of Technische Hochschule Ingolstadt",
    "thi-linux-macos-setup": "Unofficial community notes for Linux and macOS at THI",
    "Tiny4Linux": "OBSBOT camera controller by OpenFoxes, with my patch for the Tiny 4K",
    "macke": "Compositional analysis with KLEE, from my master’s thesis (2016)",
}
# Where a banner leads, if not to the live page or the repository.
LINK = {
    "sectile": "https://github.com/hutzelmann/sectile",  # until its page is up
    "Tiny4Linux": "https://github.com/OpenFoxes/Tiny4Linux/pull/169",
}
ALT = {
    "glassbox-ctf": "A challenge showing the database error and the SQL query an attack produced",
    "thesis-proposal-skills": "Eight of the skills as merit badges: ideate, lit-search, write, check, review, publish, supervise and import",
    "difftych": "Two versions of a page: a new and an old line shine, a line that only moved is half lit, the rest is dim",
    "sectile": "Small previews of all pages in rows under three chapter headings, with one page enlarged",
    "compact-latex-article": "Top of an article typeset with the document class",
    "exam-countdown": "The timer in large white digits on black, with a bar for the remaining time",
    "BeamerThemeEsplanade": "Several slides made with the theme: title, blocks, figure, table and code",
    "thi-linux-macos-setup": "Start page of the notes, with a choice of operating system",
    "Tiny4Linux": "A small camera labelled Tiny 4K, connected to the control window of the program",
    "macke": "Chart from the thesis: MACKE covers far more code deep inside a program than KLEE",
}


# A repository with its own text must be there, so that a short list is noticed.
KNOWN = LINE.keys() | ALT.keys()


def profile_order(text):
    """The names of the links to GitHub, in order; a fork is labelled owner/name."""
    labels = re.findall(r"\[([^\]]+)\]\(https://github\.com/", text)
    return list(dict.fromkeys(label.split("/")[-1] for label in labels))


def banner(repo):
    name, esc = repo["name"], html.escape
    live = repo.get("homepageUrl") or ""
    if not live.startswith(f"https://{USER}.github.io/"):
        live = f"https://github.com/{USER}/{name}"
    url = LINK.get(name, live)
    line = LINE.get(name) or repo.get("description") or ""
    image = next((f"img/{name}.{e}" for e in ("webp", "svg", "png") if (HERE / "img" / f"{name}.{e}").exists()), None)
    if image:
        picture = f'<img src="{esc(image)}" alt="{esc(ALT.get(name, ""))}" width="960" height="540">'
    else:
        soft = esc(name).replace("-", "-<wbr>")
        picture = f'<span class="name" aria-hidden="true">{soft}</span>'
    text = f"\n      <p>{esc(line)}</p>" if line else ""
    return f"""    <li><a href="{esc(url)}">
      <div class="banner">{picture}</div>
      <h2>{esc(name)}</h2>{text}
    </a></li>"""


def main():
    listed = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    repos = {r["name"]: r for r in listed if r["name"] not in LEFT_OUT}
    missing = sorted(KNOWN - repos.keys(), key=str.lower)
    if len(listed) < AT_LEAST or missing:
        sys.exit(f"refusing to build from {len(listed)} repositories, missing: {', '.join(missing) or 'none'}")
    profile = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
    linked = [n for n in profile_order(profile) if n in repos]
    unlinked = sorted(KNOWN - set(linked), key=str.lower)
    if len(unlinked) > UNLINKED:
        sys.exit(f"refusing to build, not linked on the profile: {', '.join(unlinked)}")
    new = sorted(set(repos) - set(linked), key=str.lower)
    page = (HERE / "template.html").read_text(encoding="utf-8")
    page = page.replace("<!--banners-->", "\n".join(banner(repos[n]) for n in linked + new))
    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(HERE / "img", SITE / "img")
    (SITE / "index.html").write_text(page, encoding="utf-8")
    print(f"{len(repos)} banners, not on the profile: {', '.join(new) or 'none'}")


if __name__ == "__main__":
    main()
