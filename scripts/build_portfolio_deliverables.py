from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
DELIVERABLES = ROOT / "deliverables"
ASSETS.mkdir(exist_ok=True)
DELIVERABLES.mkdir(exist_ok=True)

PORTFOLIO_URL = "https://diegooyanes.github.io/diegoyanes-portfolio/"
PLANNER_URL = "https://github.com/diegooyanes/student-task-planner"
PLANNER_DEMO_URL = "https://student-task-planner-nine.vercel.app/"
TILE_URL = "https://leetcode.com/playground/WR2FTvPo"


def pdf_resume(output_path: Path) -> None:
    styles = getSampleStyleSheet()
    navy = colors.HexColor("#0f172a")
    blue = colors.HexColor("#1d4ed8")
    slate = colors.HexColor("#334155")
    rule = colors.HexColor("#cbd5e1")

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        leftMargin=0.55 * inch,
        rightMargin=0.55 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.46 * inch,
        title="Diego Yanes Garcia Resume",
        author="Diego Yanes Garcia",
        subject="Software engineering resume",
    )

    name = ParagraphStyle(
        "Name", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=20,
        leading=22, textColor=navy, alignment=TA_CENTER, spaceAfter=4,
    )
    contact = ParagraphStyle(
        "Contact", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2,
        leading=10, textColor=slate, alignment=TA_CENTER, spaceAfter=8,
    )
    section = ParagraphStyle(
        "Section", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=10.4,
        leading=12, textColor=navy, spaceBefore=6, spaceAfter=3,
        borderWidth=0, borderPadding=0,
    )
    item_title = ParagraphStyle(
        "ItemTitle", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9,
        leading=10.6, textColor=navy, spaceBefore=2, spaceAfter=0.8,
    )
    body = ParagraphStyle(
        "Body", parent=styles["Normal"], fontName="Helvetica", fontSize=8.25,
        leading=10.1, textColor=slate, spaceAfter=2,
    )
    bullet = ParagraphStyle(
        "Bullet", parent=body, leftIndent=9, firstLineIndent=-7, bulletIndent=0,
        spaceAfter=1.6,
    )
    meta = ParagraphStyle(
        "Meta", parent=body, fontName="Helvetica-Oblique", fontSize=7.9,
        leading=9.5, textColor=blue,
    )

    story = [
        Paragraph("DIEGO YANES GARCIA", name),
        Paragraph(
            'Barbourville, KY &nbsp;|&nbsp; '
            '<link href="mailto:diegoyanesgarcia@gmail.com">diegoyanesgarcia@gmail.com</link> &nbsp;|&nbsp; '
            '<link href="https://www.linkedin.com/in/diego-yanes-garcia-a804b2358/">LinkedIn</link> &nbsp;|&nbsp; '
            '<link href="https://github.com/diegooyanes">GitHub</link> &nbsp;|&nbsp; '
            f'<link href="{PORTFOLIO_URL}">Portfolio</link>',
            contact,
        ),
    ]

    def heading(text: str):
        story.extend([
            Paragraph(text, section),
            Spacer(1, 1),
            Paragraph("", ParagraphStyle("Rule", parent=body, borderWidth=0.5, borderColor=rule, leading=1, spaceAfter=2)),
        ])

    heading("EDUCATION")
    story.append(Paragraph("Union Commonwealth University - Barbourville, KY", item_title))
    story.append(Paragraph("Bachelor of Science in Computer Science | Expected May 2027", body))
    story.append(Paragraph("4.0/4.0 collegiate GPA | Dean's List every completed semester", meta))
    story.append(Paragraph("Relevant coursework: Data Structures, Algorithms, Database Programming, Software Engineering, Computer Architecture, Systems Analysis and Design, and Linear Algebra", body))

    heading("TECHNICAL SKILLS")
    story.append(Paragraph("<b>Languages:</b> Python, TypeScript, JavaScript, SQL; coursework experience with C++", body))
    story.append(Paragraph("<b>Frontend:</b> React, Vite, React Router, React Context, HTML, CSS", body))
    story.append(Paragraph("<b>Backend and data:</b> Supabase Auth, PostgreSQL, Row Level Security, SQLite, FastAPI, REST APIs", body))
    story.append(Paragraph("<b>Tools and testing:</b> Git, GitHub, VS Code, Vitest, React Testing Library, Vercel", body))

    heading("PROJECTS")
    projects = [
        (
            f'<link href="{PLANNER_URL}">Student Task Planner</link> | Frontend Development | 2026',
            "React | TypeScript | Supabase | PostgreSQL | Vitest | Vercel",
            "Built a responsive React and TypeScript task planner with Supabase authentication, user-specific CRUD, and an external holiday API.",
        ),
        (
            f'<link href="{TILE_URL}">Tile Floor Pattern</link> | Algorithms | 2026',
            "Python | Dynamic Programming | Algorithm Analysis",
            "Implemented a Python domino-tiling algorithm using bottom-up dynamic programming and explained its complexity and edge cases in a technical interview.",
        ),
        (
            "Survival Scenario Database | Academic Project | 2025",
            "MySQL | SQL | Relational Design",
            "Designed a relational database and wrote queries to add, retrieve, group, update, and clean scenario records.",
        ),
        (
            "Offline AI Document Assistant | In Progress | 2026-Present",
            "Python | Offline RAG Architecture",
            "Designed an offline-first architecture for local document ingestion, retrieval, and citation-grounded responses.",
        ),
    ]
    for title, tech, description in projects:
        story.append(KeepTogether([
            Paragraph(title, item_title),
            Paragraph(tech, meta),
            Paragraph(f"• {description}", bullet),
        ]))

    heading("EXPERIENCE AND LEADERSHIP")
    story.append(Paragraph("Student Dining Services Worker | York University | Aug 2024-May 2025", item_title))
    story.append(Paragraph("• Prepared and served food, operated checkout, restocked supplies, and maintained clean service areas in a fast-paced campus environment.", bullet))
    story.append(Paragraph("Soccer Team Leadership Group Member | Union Commonwealth University | Fall 2026-Present", item_title))
    story.append(Paragraph("• Support teammates with questions and concerns and communicate player perspectives to the coaching staff.", bullet))

    heading("ADDITIONAL INFORMATION")
    story.append(Paragraph("Spanish (native) | English (professional working proficiency; undergraduate studies completed in English)", body))

    doc.build(story)


def set_doc_defaults(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.72)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.78)
    section.right_margin = Inches(0.78)

    styles = doc.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10.5)
    styles["Normal"].font.color.rgb = RGBColor(51, 65, 85)
    styles["Normal"].paragraph_format.space_after = Pt(7)
    styles["Normal"].paragraph_format.line_spacing = 1.08

    for name, size in (("Title", 21), ("Heading 1", 13), ("Heading 2", 11)):
        style = styles[name]
        style.font.name = "Aptos Display"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(8)
        style.paragraph_format.space_after = Pt(5)

    styles["Heading 1"].paragraph_format.space_before = Pt(12)
    styles["Heading 1"].paragraph_format.space_after = Pt(6)

    title_properties = styles["Title"]._element.get_or_add_pPr()
    title_border = title_properties.find(qn("w:pBdr"))
    if title_border is not None:
        title_properties.remove(title_border)


def add_hyperlink(paragraph, text: str, url: str):
    relationship_id = paragraph.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)
    run = OxmlElement("w:r")
    properties = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1D4ED8")
    properties.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    properties.append(underline)
    run.append(properties)
    text_element = OxmlElement("w:t")
    text_element.text = text
    run.append(text_element)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_resume_content(doc: Document) -> None:
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("Diego Yanes Garcia Resume")

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(8)
    contact.add_run("Barbourville, KY | diegoyanesgarcia@gmail.com | ")
    add_hyperlink(contact, "LinkedIn", "https://www.linkedin.com/in/diego-yanes-garcia-a804b2358/")
    contact.add_run(" | ")
    add_hyperlink(contact, "GitHub", "https://github.com/diegooyanes")
    contact.add_run(" | ")
    add_hyperlink(contact, "Portfolio", PORTFOLIO_URL)

    doc.add_heading("Education", level=1)
    p = doc.add_paragraph()
    p.add_run("Union Commonwealth University, Barbourville, Kentucky\n").bold = True
    p.add_run("Bachelor of Science in Computer Science, expected May 2027\n")
    p.add_run("4.0/4.0 collegiate GPA and Dean's List every completed semester")

    doc.add_heading("Technical Skills", level=1)
    skills = (
        "Languages: Python, TypeScript, JavaScript, SQL, and C++. "
        "Frontend: React, Vite, React Router, React Context, HTML, and CSS. "
        "Backend and data: Supabase Auth, PostgreSQL, Row Level Security, SQLite, FastAPI, and REST APIs. "
        "Tools and testing: Git, GitHub, VS Code, Vitest, React Testing Library, and Vercel."
    )
    doc.add_paragraph(skills)

    doc.add_heading("Projects", level=1)
    project_data = [
        ("Student Task Planner", PLANNER_URL, "React, TypeScript, Supabase, PostgreSQL, Vitest, and Vercel", "Built a responsive React and TypeScript task planner with Supabase authentication, user-specific CRUD, and an external holiday API."),
        ("Tile Floor Pattern", TILE_URL, "Python, dynamic programming, and algorithm analysis", "Implemented a Python domino-tiling algorithm using bottom-up dynamic programming and explained its complexity and edge cases in a technical interview."),
        ("Survival Scenario Database", None, "MySQL, SQL, and relational design", "Designed a relational database and wrote queries to add, retrieve, group, update, and clean scenario records."),
        ("Offline AI Document Assistant", None, "Python and offline RAG architecture", "Designed an offline-first architecture for local document ingestion, retrieval, and citation-grounded responses."),
    ]
    for name, url, tech, description in project_data:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        if url:
            add_hyperlink(p, name, url)
        else:
            p.add_run(name).bold = True
        p.add_run(f" - {tech}").italic = True
        p.paragraph_format.space_after = Pt(1)
        bullet = doc.add_paragraph(description, style="List Bullet")
        bullet.paragraph_format.space_after = Pt(3)

    doc.add_heading("Experience and Leadership", level=1)
    p = doc.add_paragraph()
    p.add_run("Student Dining Services Worker, York University | Aug 2024-May 2025\n").bold = True
    p.add_run("Prepared and served food, operated checkout, restocked supplies, and maintained clean service areas in a fast-paced campus environment.")
    p.paragraph_format.space_after = Pt(8)
    p = doc.add_paragraph()
    p.add_run("Soccer Team Leadership Group Member, Union Commonwealth University | Fall 2026-Present\n").bold = True
    p.add_run("Support teammates with questions and concerns and communicate player perspectives to the coaching staff.")
    p.paragraph_format.space_before = Pt(2)

    doc.add_heading("Additional Information", level=1)
    doc.add_paragraph("Spanish (native) | English (professional working proficiency; undergraduate studies completed in English)")


def reflection_docx(course: str, output_path: Path) -> None:
    doc = Document()
    set_doc_defaults(doc)

    title = doc.add_paragraph(style="Title")
    title.add_run(f"{course} Portfolio Reflection")
    intro = doc.add_paragraph("I am using my custom portfolio website for this assignment.")
    intro.runs[0].bold = True

    link_paragraph = doc.add_paragraph()
    link_paragraph.add_run("Portfolio: ")
    add_hyperlink(link_paragraph, PORTFOLIO_URL, PORTFOLIO_URL)

    if course == "Frontend Development":
        doc.add_heading("Student Task Planner", level=1)
        doc.add_paragraph(
            "I built Student Task Planner to keep assignments from Rize, Canvas, and my other classes in one place. "
            "Students enter their assignments, set due dates, and track what they have completed. I used React and "
            "TypeScript for the interface, Supabase for sign-in and task storage, and Nager.Date to show upcoming U.S. "
            "holidays. One challenge was keeping tasks in sync across pages while making sure each student could only "
            "access their own tasks. I tested task changes, login, and permissions. This project combines my interest in "
            "practical software with skills in frontend development, working with data, and testing."
        )
        doc.add_heading("My Contribution and Learning", level=1)
        doc.add_paragraph(
            "I built the interface, routing, authentication flow, task operations, and responsive layouts. AuthContext "
            "tracks the signed-in session, and TaskContext updates the visible task list after each successful operation. "
            "Supabase Row Level Security protects each user's records. I also handled loading, empty, and error states for "
            "the holiday API so the task features still work when that service is unavailable."
        )
        doc.add_paragraph(
            "I used AI to help me understand Supabase and as support while working on authentication, storage, and responsive "
            "CSS. I checked the steps against documentation, reviewed the code, and personally tested login, persistence, "
            "account separation, administrator permissions, and layouts at different sizes. The repository records 15 passing "
            "tests, a successful lint check, and a successful production build on December 2, 2026."
        )
        source = doc.add_paragraph()
        source.add_run("Project links: ")
        add_hyperlink(source, "GitHub repository", PLANNER_URL)
        source.add_run(" | ")
        add_hyperlink(source, "Live application", PLANNER_DEMO_URL)
    else:
        doc.add_heading("Tile Floor Pattern", level=1)
        doc.add_paragraph(
            "In my Algorithms technical interview project, I wrote a Python function that counts how many ways dominoes can "
            "cover a floor with two rows. I started with a recursive solution and saw that it calculated the same widths "
            "several times. I then used bottom-up dynamic programming and kept only the two most recent counts. I tested the "
            "empty floor, small examples, and larger widths. This project combines Python, problem-solving, and technical "
            "communication. I had to explain where the recurrence came from and why the final version uses less time and space."
        )
        doc.add_heading("Algorithm and Learning", level=1)
        doc.add_paragraph(
            "A vertical first domino leaves a 2-by-(n-1) floor. Two horizontal first dominoes leave a 2-by-(n-2) floor. "
            "Those cases give ways(n) = ways(n-1) + ways(n-2), with ways(0) = ways(1) = 1. Direct recursion repeats "
            "subproblems and has an exponential time bound. The final loop visits each width once and keeps two previous "
            "values, giving O(n) time and O(1) auxiliary values under the usual constant-cost arithmetic model."
        )
        doc.add_paragraph(
            "The technical interview required more than writing working code. I explained the recurrence, compared alternatives, "
            "identified edge cases, and checked the results for widths 0, 1, 2, 3, 5, and 10. That process strengthened my "
            "ability to connect an implementation to its correctness and complexity."
        )
        source = doc.add_paragraph()
        source.add_run("Project link: ")
        add_hyperlink(source, "LeetCode Playground", TILE_URL)

    doc.add_page_break()
    add_resume_content(doc)

    properties = doc.core_properties
    properties.title = f"{course} Portfolio Reflection"
    properties.author = "Diego Yanes Garcia"
    properties.subject = "Career Assignment Portfolio Update"
    doc.save(output_path)


if __name__ == "__main__":
    resume_asset = ASSETS / "Diego_Yanes_Resume.pdf"
    resume_copy = DELIVERABLES / "Diego_Yanes_Resume_Updated.pdf"
    pdf_resume(resume_asset)
    pdf_resume(resume_copy)
    reflection_docx("Frontend Development", DELIVERABLES / "Frontend_Development_Portfolio_Reflection.docx")
    reflection_docx("Algorithms", DELIVERABLES / "Algorithms_Portfolio_Reflection.docx")
    print(f"Created {resume_asset}")
    print(f"Created {resume_copy}")
    print("Created two portfolio reflection documents")
