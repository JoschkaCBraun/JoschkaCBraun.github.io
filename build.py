from typing import List, Dict, Tuple
from html import escape
from pybtex.database.input import bibtex
# ignore f strings linter error (f string without interpolation W1309)
# pylint: disable=W1309

def get_personal_data() -> Tuple[List[str], str, str, str]:
    """Get personal data for the homepage."""
    name = ["Joschka", "Braun"]
    email = "joschkacbraun@gmail.com"
    twitter = "BraunJoschka"
    github = "JoschkaCBraun"
    linkedin = "joschka-braun"
    bluesky = "joschkabraun.bsky.social"
    orcid = "0009-0001-0281-2091"
    bio_text = f"""
                <p>
                    I’m an AI safety researcher at <a href="https://www.apolloresearch.ai/" target="_blank">Apollo Research</a>, working on a science of scheming. I study how misaligned behaviours emerge and persist during RL post-training.
                </p>
                <p>
                    Previously, I researched <a href="https://arxiv.org/abs/2604.28182" target="_blank">exploration hacking</a> at <a href="https://www.matsprogram.org/" target="_blank">MATS</a> and <a href="https://arxiv.org/abs/2505.22637" target="_blank">steering vectors</a> at the universities of Tübingen and Cambridge.
                </p>
                <p>
                    I expect AI to be transformative, and I want to help make it safe and socially beneficial.
                </p>
                """
    footer = """
            <div class="col-sm-12" style="">
                <h4>Homepage Template</h4>
                <p>
                    This website is based on the template of <a href="https://m-niemeyer.github.io/" target="_blank">Michael Niemeyer</a>. Check out his <a href="https://github.com/m-niemeyer/m-niemeyer.github.io" target="_blank">Github repository</a> for instructions on how to use it.
                </p>
            </div>
    """
    links_html = f"""
    <div class='container'>
        <div class='row justify-content-center'>
            <div class='col-auto mb-2'><a href='mailto:{email}'><i class='far fa-envelope-open fa-lg'></i> Mail</a></div>
            <div class='col-auto mb-2'><a href='https://github.com/{github}' target='_blank'><i class='fab fa-github fa-lg'></i> Github</a></div>
            <div class='col-auto mb-2'><a href='https://huggingface.co/Joschka' target='_blank'><img src='assets/huggingface-logo.svg' alt='Hugging Face' style='width: 27px; height: 27px; vertical-align: middle; margin-right: 4px;'> Hugging Face</a></div>
            <div class='col-auto mb-2'><a href='https://scholar.google.com/citations?&hl=en&user=hsNmAWYAAAAJ&hl=en' target='_blank'><i class='fa-solid fa-book'></i> Scholar</a></div>
            <div class='col-auto mb-2'><a href='https://orcid.org/{orcid}' target='_blank'><i class='fa-brands fa-orcid'></i> ORCID</a></div>
            <div class='col-auto mb-2'><a href='https://x.com/{twitter}' target='_blank'><i class='fab fa-x-twitter fa-lg'></i> X</a></div>
            <div class='col-auto mb-2'><a href='https://bsky.app/profile/{bluesky}' target='_blank'><img src='assets/bluesky-logo.svg' alt='Bluesky' style='width: 16px; height: 16px; vertical-align: middle; margin-right: 4px; display: inline-block;' onerror="this.style.display='none'; this.nextSibling.style.display='inline';"><i class='fas fa-cloud' style='display: none; color: #0085FF;'></i> Bluesky</a></div>
            <div class='col-auto mb-2'><a href='https://www.linkedin.com/in/{linkedin}' target='_blank'><i class='fab fa-linkedin fa-lg'></i> LinkedIn</a></div>
        </div>
    </div>
    """

    return name, bio_text, footer, links_html


def get_author_dict() -> Dict[str, str]:
    """Get a dictionary of authors and their links."""
    return {
        "David Krueger": "https://scholar.google.ca/citations?user=5Uz70IoAAAAJ&hl=en",
        "Dmitrii Krasheninnikov": "https://krasheninnikov.github.io/about/",
        "Seyed Ali Bahrainian": "https://scholar.google.ch/citations?user=UkzwC_EAAAAJ&hl=en",
        "Carsten Eickhoff": "https://scholar.google.com/citations?user=QQi1_rAAAAAJ&hl=en",
        "NLP-health": "https://health-nlp.com/",
        "KASL": "https://www.kasl.ai/",
        "Usman Anwar" : "https://uzman-anwar.github.io/",
        "Robert Kirk" : "https://robertkirk.github.io/",
        "Daniel Tan" : "https://dtch1997.github.io/",
        "Bálint Mucsányi": "https://scholar.google.com/citations?user=NexA8EEAAAAJ&hl=en",
        "Damon Falck": "https://scholar.google.com/citations?hl=en&user=_TQEoLgAAAAJ",
        "Eyon Jang": "https://scholar.google.com/citations?user=jXfklAEAAAAJ",
        "Roland S. Zimmermann": "https://rzimmermann.com/",
        "Scott Emmons": "https://scholar.google.com/citations?user=LoT0z6oAAAAJ&hl=en",
        "David Lindner": "https://scholar.google.com/citations?user=p_aH5fgAAAAJ&hl=en",
        "Nathalie Kirch": "https://scholar.google.com/citations?user=pSMaHaAAAAAJ",
        "Jason Brown": "https://www.lesswrong.com/users/jason-r-brown",
        "Helen Yannakoudakis": "https://www.kcl.ac.uk/people/helen-yannakoudakis",
        "Achu Menon": "https://achyutha11.github.io/",
        "Perusha Moodley": "https://scholar.google.com/citations?user=gGLCnwMAAAAJ",
        "Teun van der Weij": "https://teunvanderweij.com/",
        "Paul M. Schindler": "https://www.linkedin.com/in/paul-manuel-schindler-13061998",
        "Paul Schindler": "https://www.linkedin.com/in/paul-manuel-schindler-13061998",
        "Gabriel Wu": "https://gabrieldwu.com/about/",
        "Richard Qi": "https://www.linkedin.com/in/rqi3",
        "Buck Shlegeris": "https://www.shlegeris.com/",
        "Alexander Meinke": "https://www.alexmeinke.de/",
        "Eduard Hübner": "https://de.linkedin.com/in/eduard-h%C3%BCbner-9b3400154",
        "Nina Żukowska": "https://explainablemachines.com/members/nina-zukowska.html",
        "Alexander Panfilov": "https://kotekjedi.github.io/",
    }


def generate_person_html(
    persons,
    connection=", ",
    make_bold=True,
    make_bold_name="Joschka Braun",
    add_links=True,
) -> str:
    """Generate HTML for a list of persons. Preserves literal asterisks in names but matches links/bold against a canonical name without asterisks."""
    links = get_author_dict() if add_links else {}
    s = ""
    for p in persons:
        string_part_i = ""
        for name_part_i in (
            p.get_part("first")
            + p.get_part("middle")
            + p.get_part("prelast")
            + p.get_part("last")
        ):
            if string_part_i != "":
                string_part_i += " "
            string_part_i += name_part_i

        # Keep the original display (which may include trailing asterisks)
        display_name = string_part_i
        # Canonical name for matching (strip any asterisks and surrounding whitespace)
        canonical_name = display_name.replace("*", "").strip()

        # Determine formatting
        is_bold = make_bold and canonical_name == make_bold_name
        is_link = add_links and (canonical_name in links.keys())

        rendered = display_name
        if is_bold:
            rendered = f'<span style="font-weight: bold">{rendered}</span>'
        if is_link:
            href = links[canonical_name]
            # Make the whole rendered text clickable
            rendered = f'<a href="{href}" target="_blank">{rendered}</a>'

        if p != persons[-1]:
            rendered += connection
        s += rendered
    return s


def get_paper_entry(entry_key, entry, *, prefer_blog=False) -> str:
    """Generate HTML for a paper, post, or project entry."""
    s = """<div style="margin-bottom: 3em;"> <div class="row">"""
    if "img" in entry.fields:
        s += """<div class="col-sm-3">"""
        s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
        s += """</div><div class="col-sm-9">"""
    else:
        s += """<div class="col-sm-9 offset-sm-3">"""

    # Blog titles link to the post, while paper titles link to the publication.
    if prefer_blog and "blog" in entry.fields:
        fields_key = "blog"
    elif "pdf" in entry.fields.keys():
        fields_key = "pdf"
    elif "slides" in entry.fields.keys():
        fields_key = "slides"
    elif "blog" in entry.fields:
        fields_key = "blog"
    else:
        fields_key = "html"

    if "award" in entry.fields.keys():
        s += f"""<a href="{entry.fields[fields_key]}" target="_blank">{entry.fields['title']}</a> <span style="color: red;">({entry.fields['award']})</span><br>"""
    else:
        s += f"""<a href="{entry.fields[fields_key]}" target="_blank">{entry.fields['title']}</a> <br>"""

    s += f"""{generate_person_html(entry.persons['author'])} <br>"""
    if "authornote" in entry.fields:
        s += f"<small>{escape(entry.fields['authornote'])}</small><br>"
    date = entry.fields.get("date", entry.fields["year"])
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {escape(date)} <br>"""
    if "description" in entry.fields:
        s += f"""<p class="mb-1">{escape(entry.fields['description'])}</p>"""


    artefacts = {
        "html": "Project Page",
        "pdf": "Paper",
        "supp": "Supplemental",
        "video": "Video",
        "poster": "Poster",
        "code": "Code",
        "data": "Data",
        "slides": "Slides",
        "arxiv": "arXiv",
        "blog": "Blog",
        "blogversion": "Blog version",
        "ai4good": "AI4GOOD poster",
        "tae": "Trust-AI-Eval poster",
    }
    i = 0
    for k, v in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += " / "
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1

    cite_type = "misc" if entry.type == "misc" else "InProceedings"
    cite = "<pre><code>@" + cite_type + "{" + f"{entry_key},\n"
    cite += (
        "\tauthor = {"
        + f"{generate_person_html(entry.persons['author'], make_bold=False, add_links=False, connection=' and ')}"
        + "},\n"
    )
    for entr in ["title", "booktitle", "year"]:
        cite += f"\t{entr} = " + "{" + f"{entry.fields[entr]}" + "},\n"
    
    for field in ["month", "day", "url", "note"]:
        if field in entry.fields:
            cite += f"\t{field} = " + "{" + escape(entry.fields[field]) + "},\n"

    # Add eprint field if it exists
    if "eprint" in entry.fields.keys():
        cite += f"\teprint = " + "{" + f"{entry.fields['eprint']}" + "},\n"
    
    cite += """}</code></pre>"""
    s += (
        " /"
        + f"""<button class="btn btn-link" type="button" data-toggle="collapse" data-target="#collapse{entry_key}" aria-expanded="false" aria-controls="collapseExample" style="margin-left: -6px; margin-top: -2px;">Expand bibtex</button><div class="collapse" id="collapse{entry_key}"><div class="card card-body">{cite}</div></div>"""
    )
    s += """ </div> </div> </div>"""
    return s

def get_talk_entry(entry_key, entry) -> str:
    """Generate HTML for a talk entry."""
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
    s += """</div><div class="col-sm-9">"""
    s += f"""{entry.fields['title']}<br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {entry.fields['year']} <br>"""

    artefacts = {'slides': 'Slides', 'video': 'Recording'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1
        else:
            print(f'[{entry_key}] Warning: Field {k} missing!')
    s += """ </div> </div> </div>"""
    return s

def get_public_debate_entry(entry_key, entry) -> str:
    """Generate HTML for a public debate entry."""
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Debate image">"""
    s += """</div><div class="col-sm-9">"""
    s += f"""{entry.fields['title']}<br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['description']}</span><br>"""

    artefacts = {'video': 'Video', 'link': 'Link'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1
        else:
            print(f'[{entry_key}] Warning: Field {k} missing!')
    s += """ </div> </div> </div>"""
    return s

def get_bibliography_html(filename, *, prefer_blog=False) -> str:
    """Render entries in their order in a BibTeX file."""
    parser = bibtex.Parser()
    bib_data = parser.parse_file(filename)
    return "".join(
        get_paper_entry(key, entry, prefer_blog=prefer_blog)
        for key, entry in bib_data.entries.items()
    )

def get_talks_html() -> str:
    """Generate HTML for the talks."""
    parser = bibtex.Parser()
    bib_data = parser.parse_file('talk_list.bib')
    keys = bib_data.entries.keys()
    s = ""
    for k in keys:
        s+= get_talk_entry(k, bib_data.entries[k])
    return s

def get_public_debates_html() -> str:
    """Generate HTML for the public debates."""
    parser = bibtex.Parser()
    bib_data = parser.parse_file('public_debates_list.bib')
    keys = bib_data.entries.keys()
    s = ""
    for k in keys:
        s += get_public_debate_entry(k, bib_data.entries[k])
    return s

def get_index_html() -> str:
    """Generate the HTML for the index page."""
    pub = get_bibliography_html("publication_list.bib")
    research_blog = get_bibliography_html("research_blog_posts.bib", prefer_blog=True)
    talks = get_talks_html()
    misc = get_bibliography_html("miscellaneous_list.bib")
    public_debates = get_public_debates_html()
    name, bio_text, footer, links_html = get_personal_data()
    s = f"""
    <!doctype html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta name="description" content="Joschka Braun is an AI safety researcher at Apollo Research studying how misaligned behaviours emerge and persist during RL post-training.">
        <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/css/bootstrap.min.css" crossorigin="anonymous">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" integrity="sha512-DTOQO9RWCH3ppGqcWaEA1BIZOC6xxalwEsw9c2QQeAIftl+Vegovlnee1c9QX4TctnWMn13TZye+giMm8e2LwA==" crossorigin="anonymous" referrerpolicy="no-referrer" />
        <title>{name[0] + ' ' + name[1]}</title>
        <link rel="icon" type="image/x-icon" href="assets/icon.ico">
    </head>

    <body>
        <div class="container">
            <div class="row" style="margin-top: 3em;">
                <div class="col-sm-12" style="margin-bottom: 1em; text-align: center;">
                    <h3 class="display-4"><span style="font-weight: bold;">{name[0]}</span> {name[1]}</h3>
                    {links_html}
                </div>
                <div class="col-md-7">
                    {bio_text}
                </div>
                <div class="col-md-4 text-center" style="">
                    <div style="width: 220px; max-width: 100%; aspect-ratio: 1; border-radius: 50%; overflow: hidden; margin: 0 auto;">
                        <img src="assets/img/profile-2026.jpg" width="7464" height="7464" style="display: block; width: 100%; height: 100%; object-fit: cover; transform: translateX(-10px) scale(1.35); transform-origin: 50% 0;" alt="Joschka Braun">
                    </div>
                </div>
            </div>
            <div class="row" style="margin-top: 1em;">
                <div class="col-sm-12" style="">
                    <h4>Publications</h4>
                    {pub}
                </div>
            </div>
            <div class="row" style="margin-top: 3em;">
                <div class="col-sm-12" style="">
                    <h4>Research Blog Posts</h4>
                    {research_blog}
                </div>
            </div>
            <div class="row" style="margin-top: 3em;">
                <div class="col-sm-12" style="">
                    <h4>Talks</h4>
                    {talks}
                </div>
            </div>
            <div class="row" style="margin-top: 3em;">
                <div class="col-sm-12" style="">
                    <h4>Public Debates</h4>
                    {public_debates}
                </div>
            </div>
            <div class="row" style="margin-top: 3em;">
                <div class="col-sm-12" style="">
                    <h4>Miscellaneous</h4>
                    {misc}
                </div>
            </div>
            <div class="row" style="margin-top: 3em; margin-bottom: 1em;">
                {footer}
            </div>
        </div>

        <!-- Optional JavaScript -->
        <!-- jQuery first, then Popper.js, then Bootstrap JS -->
        <script src="https://code.jquery.com/jquery-3.2.1.slim.min.js"
        integrity="sha384-KJ3o2DKtIkvYIK3UENzmM7KCkRr/rE9/Qpg6aAZGJwFDMVNA/GpGFF93hXpG5KkN"
        crossorigin="anonymous"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.12.9/umd/popper.min.js"
        integrity="sha384-ApNbgh9B+Y1QKtv3Rn7W3mgPxhU9K/ScQsAP7hUibX39j7fakFPskvXusvfa0b4Q"
        crossorigin="anonymous"></script>
        <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/js/bootstrap.min.js"
        integrity="sha384-JZR6Spejh4U02d8jOt6vLEHfe/JQGiRRSQQxSfFWpi1MquVdAyjUar5+76PVCmYl"
        crossorigin="anonymous"></script>
    </body>

    </html>
    """
    return s


def write_index_html(filename="index.html") -> None:
    s = get_index_html()
    with open(filename, "w") as f:
        f.write(s)
    print(f"Written index content to {filename}.")


if __name__ == "__main__":
    write_index_html("index.html")
