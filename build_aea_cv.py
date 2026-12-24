#!/usr/bin/env python3
"""Build the AEA Data Editor Research Aide (LDI Replication Lab) application CV.

Output: cv/CV_WangZihao_AEA_DataEditor.docx  (convert to PDF afterwards)
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/Users/henrywzh/Documents/GitHub/cv/CV_WangZihao_AEA_DataEditor.docx"
doc = Document()

sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.top_margin = sec.bottom_margin = Inches(0.75)
sec.left_margin = sec.right_margin = Inches(0.85)

st = doc.styles["Normal"]
st.font.name = "Avenir"
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Songti SC")
st.paragraph_format.space_after = Pt(0)
st.paragraph_format.line_spacing = 1.05

RIGHT = Inches(6.8)  # usable width, right tab stop


def para(text="", *, size=10, bold=False, italic=False, color=None,
         before=0, after=1, spacing=1.05, indent=0.0, hanging=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = spacing
    if indent:
        pf.left_indent = Inches(indent)
    if hanging:
        pf.first_line_indent = Inches(-hanging)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = color
    return p


def bottom_rule(p, color="B5B5B5", sz="6"):
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "3")
    bottom.set(qn("w:color"), color)
    bdr.append(bottom)
    pPr.append(bdr)


def section(title):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(14)
    pf.space_after = Pt(5)
    r = p.add_run(title.upper())
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    bottom_rule(p)
    return p


def entry(title, date, org):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(7)
    pf.space_after = Pt(0)
    pf.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(10.5)
    r2 = p.add_run("\t" + date)
    r2.font.size = Pt(9.5)
    r2.bold = True
    if org:
        q = doc.add_paragraph()
        q.paragraph_format.space_after = Pt(2)
        q.paragraph_format.line_spacing = 1.05
        rr = q.add_run(org)
        rr.italic = True
        rr.font.size = Pt(9.5)
        rr.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    return p


def bullet(text, *, before=0, after=1):
    p = doc.add_paragraph(style="List Bullet")
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.05
    pf.left_indent = Inches(0.24)
    pf.first_line_indent = Inches(-0.16)
    r = p.add_run(text)
    r.font.size = Pt(9.5)
    return p


# ---------------- header ----------------
p = para("Wang Zihao", size=24, bold=True, after=1)
p = para("Department of Psychology and Behavioral Sciences, Zhejiang University", size=10, after=1)
p = para("psychwangzihao@zju.edu.cn  ·  psychwangzihao.github.io  ·  ORCID 0009-0000-3877-3496",
         size=9.5, color=RGBColor(0x33, 0x33, 0x33), after=3)
p = para("Incoming exchange student, Cornell University, Spring 2027  ·  available 25 Jan – 26 May 2027, "
         "10 h/week", size=9.5, italic=True, color=RGBColor(0x33, 0x33, 0x33), after=3)
p = para("Application: Student AEA Data Editor Research Aide II — LDI Replication Lab, ILR School, Cornell University",
         size=9.5, italic=True, color=RGBColor(0x33, 0x33, 0x33), after=0)

# ---------------- profile ----------------
section("Profile")
para("Psychology undergraduate in the Qiushi Honor's Program at Zhejiang University, with empirical research "
     "experience in experimental psychology: behavioral experiments, EEG/ERP and fMRI, and computational "
     "analysis of resting-state data. Works in MATLAB and Python; maintains the code and the public site "
     "behind an interdisciplinary research group. Incoming exchange student at Cornell University, Spring 2027.",
     size=10, after=0)

# ---------------- education ----------------
section("Education")
entry("Zhejiang University — B.Sc. in Psychology (Qiushi Honor's Program)", "2025 – 2029",
      "Expected June 2029 · GPA 3.93/4.3 (87.28/100)")
bullet("Relevant coursework: Experimental Design and Statistics in Psychology; Structural Equation Modeling "
       "and Its Applications; Research Techniques in Psychology; Probability and Mathematical Statistics; "
       "Linear Algebra (H); Calculus (H); Logics (H); Psychology Experiment Programming; Lab and "
       "Fundamentals of Programming.")

entry("Cornell University — College of Arts and Sciences Exchange Program", "Spring 2027",
      "Ithaca, NY · Undergraduate coursework in Cognitive Science")

entry("University of Oxford — Oxford Prospects Winter Visit", "2026",
      "Psychology: Interdisciplinary Frontiers of Behaviour and Mind in the Age of AI (grade A+)")

# ---------------- skills ----------------
section("Technical Skills")
bullet("Statistical software and programming: MATLAB, Python, C")
bullet("Statistics: experimental design; signal detection theory; regression; structural equation modeling; "
       "probability and mathematical statistics")
bullet("Experiment software: PsychoPy, jsPsych")
bullet("Reproducible workflow: Git; command line; LaTeX; Jekyll (the group's public website)")
bullet("Data: behavioral experiments, EEG/ERP, fMRI, eye-tracking; computational modeling")

# ---------------- research ----------------
section("Research Experience")

entry("BrainState — a resting-state brain-state measurement toolkit", "2026 – Present",
      "Zhejiang University")
bullet("Computes dynamic brain entropy over sliding windows, clusters the window-wise measures by k-means "
       "into recurrent brain states, and describes states by occupancy and dwell time.")
bullet("Applies the measures to patient groups against matched controls.")
bullet("Independently re-ran the analysis pipeline of the group's published brain-state work as the "
       "starting point.")

entry("Visual Mental Imagery and Aphantasia", "2026 – Present",
      "Zhejiang University · with Dr. Jianghao Liu, Paris Brain Institute (ICM)")
bullet("Uses signal detection theory to test how imagination affects perception: a near-threshold "
       "perceptual detection task paired with an imagery task.")
bullet("Built the experimental platform; responsible for participant recruitment, data collection and "
       "analysis, and quality control.")
bullet("Electrophysiological and neuromodulation measures; an fMRI study and a TMS–EEG study are in "
       "preparation.")

entry("Acquired Silent Reading Disorder: a single-case study", "2026", "Zhejiang University")
bullet("Designed and ran the behavioral battery: a 2.5-hour remote session (interview, YBOCS/VVIQ/BAIS, "
       "rapid automatized naming, five jsPsych tasks) plus an in-lab picture–text matching task over one "
       "to ten characters under five pacing conditions.")
bullet("Proposed a learned gating-deficit account of auditory imagery and followed up the case after "
       "recovery.")

# ---------------- service ----------------
section("Peer Review & Service")
entry("Reviewer, Psychological Research", "Dec 2026", "Springer Nature")
bullet("Reviewed one manuscript.")

entry("Founder and Coordinator, Consciousness Observers (CO-LAB)", "2026 – Present",
      "Zhejiang University")
bullet("Founded a cross-department student research group; designed and maintain its public website "
       "(Jekyll); hosted its inaugural forum with Professor Georg Northoff, December 2026.")

entry("Founder, “Concepts and Approaches in Psychology” Reading Group", "2026 – Present",
      "Department of Psychology and Behavioral Sciences, Zhejiang University")

# ---------------- presentations ----------------
section("Selected Presentation")
entry("Poster: Does Imagination Change Reality Judgements? A Random Three-Alternative Paradigm with "
      "Signal Detection Analysis", "Nov 2026",
      "2026 Annual Meeting of Consciousness Science Branch, Chinese Society for Cognitive Science")

# ---------------- honors ----------------
section("Selected Honors")
bullet("Best Presentation Award, Qiushi Honor's Program Research Exhibition — Nov 2026")
bullet("First-Class Scholarship, Top-Notch Student Training Program in Basic Disciplines — Nov 2026")
bullet("First-Class Scholarship — Oct 2026 · Outstanding Student — Oct 2026")
bullet("First Prize, “Mind Science and Intelligent Future” International Summer School for Top Students "
       "in Psychology — Aug 2026")

# ---------------- languages ----------------
section("Languages")
para("Chinese — native  ·  English — IELTS 8.0", size=10, after=0)

doc.save(OUT)
print("wrote", OUT)
