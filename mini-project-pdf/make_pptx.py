#!/usr/bin/env python3
"""PowerPoint v3: pixel-perfect PDF slide backgrounds + element crops that
fade in with staggered professional entrance animations, varied slide
transitions, title film on slide 1 and problem videos embedded."""
import os
import zipfile

import pymupdf
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Inches
from lxml import etree

PDF = "mini-project-pdf/USTU_AIML_SY_Mini_Project_Topic_Selection_Enhanced.pdf"
PPTX = "mini-project-pdf/USTU_AIML_Mini_Project_Presentation.pptx"
WORK = "/tmp/pptx3"
os.makedirs(WORK, exist_ok=True)
DPI = 150
S = DPI / 72.0          # px per PDF point
WHITE = (255, 255, 255)
ACCENT = (41, 56, 151)
HEADER = (40, 38, 920, 168, WHITE)


def spec(*rects):
    return list(rects)


ELEMENTS = {
    2: spec(HEADER,
            (67, 165, 251, 415, WHITE), (388, 165, 572, 415, WHITE),
            (709, 165, 893, 415, WHITE), (50, 428, 325, 472, WHITE)),
    3: spec(HEADER,
            (54, 176, 326, 396, WHITE), (344, 176, 616, 396, WHITE),
            (634, 176, 906, 396, WHITE)),
    5: spec(HEADER, (54, 180, 906, 392, WHITE),
            (570, 400, 906, 422, WHITE), (570, 427, 906, 449, WHITE),
            (570, 454, 906, 476, WHITE)),
    6: spec(HEADER, (54, 180, 466, 425, WHITE), (494, 180, 906, 425, WHITE),
            (54, 424, 906, 482, WHITE)),
    7: spec(HEADER, (54, 180, 906, 425, WHITE)),
    9: spec(HEADER, (54, 180, 906, 392, WHITE),
            (570, 400, 906, 422, WHITE), (570, 427, 906, 449, WHITE),
            (570, 454, 906, 476, WHITE)),
    10: spec(HEADER, (54, 180, 466, 425, WHITE), (494, 180, 906, 425, WHITE),
             (54, 424, 906, 482, WHITE)),
    11: spec(HEADER, (54, 180, 906, 425, WHITE)),
    13: spec(HEADER, (54, 180, 906, 392, WHITE),
             (570, 400, 906, 422, WHITE), (570, 427, 906, 449, WHITE),
             (570, 454, 906, 476, WHITE)),
    14: spec(HEADER, (54, 180, 466, 425, WHITE), (494, 180, 906, 425, WHITE),
             (54, 424, 906, 482, WHITE)),
    15: spec(HEADER, (54, 180, 906, 425, WHITE)),
    16: spec((40, 160, 660, 325, ACCENT)),
    17: spec((140, 205, 820, 325, WHITE), (340, 345, 620, 395, WHITE)),
}

TRANSITIONS = {
    2: ("wipe", {"dir": "l2r"}), 3: ("push", {"orient": "fromBottom"}),
    5: ("fade", {"thruBlk": "0"}), 6: ("dissolve", {}),
    7: ("wipe", {"dir": "tb"}), 9: ("fade", {"thruBlk": "0"}),
    10: ("dissolve", {}), 11: ("wipe", {"dir": "tb"}),
    13: ("fade", {"thruBlk": "0"}), 14: ("dissolve", {}),
    15: ("wipe", {"dir": "tb"}), 16: ("fade", {"thruBlk": "1"}),
    17: ("fade", {"thruBlk": "0"}),
}
for p in (4, 8, 12):
    TRANSITIONS[p] = ("fade", {"thruBlk": "1"})


def _e(parent, tag, attrs=None):
    el = etree.SubElement(parent, qn(tag))
    if attrs:
        for k, v in attrs.items():
            el.set(k, str(v))
    return el


def add_transition(slide, kind, attrs):
    trans = etree.Element(qn("p:transition"), {"spd": "med"})
    _e(trans, f"p:{kind}", attrs)
    sld = slide._element
    anchor = sld.find(qn("p:clrMapOvr"))
    if anchor is None:
        anchor = sld.find(qn("p:cSld"))
    anchor.addnext(trans)


def add_animations(slide, spids):
    if not spids:
        return
    sld0 = slide._element
    existing = sld0.find(qn("p:timing"))
    counter = [2]

    def nid():
        v = counter[0]
        counter[0] += 1
        return v

    timing = None
    merged_video = None
    if existing is not None:
        # Slide already has a timing tree (from add_movie: tmRoot >
        # childTnLst > [video], no mainSeq). Restructure around the video:
        # build a mainSeq holding our entrances first and the video node
        # wrapped as the final click-to-play par.
        seqchild = None
        maxid = 1
        for ctn in existing.iter(qn("p:cTn")):
            maxid = max(maxid, int(ctn.get("id", "0") or 0))
            if ctn.get("nodeType") == "mainSeq":
                seqchild = ctn.find(qn("p:childTnLst"))
        counter[0] = maxid + 1
        if seqchild is not None:
            orig_pos = len(seqchild)
        else:
            orig_pos = None
            rootctn = None
            for ctn in existing.iter(qn("p:cTn")):
                if ctn.get("nodeType") == "tmRoot":
                    rootctn = ctn
                    break
            if rootctn is None:
                return
            rootchild = rootctn.find(qn("p:childTnLst"))
            if rootchild is None:
                return
            merged_video = rootchild.find(qn("p:video"))
            seq = _e(rootchild, "p:seq", {"concurrent": "1",
                                          "nextAc": "seek"})
            seqtn = _e(seq, "p:cTn", {"id": nid(), "dur": "indefinite",
                                      "nodeType": "mainSeq"})
            seqchild = _e(seqtn, "p:childTnLst")
            for tag, evt in (("p:prevCondLst", "onPrevClick"),
                             ("p:nextCondLst", "onClick")):
                lst = _e(seq, tag)
                cond = _e(lst, "p:cond", {"evt": evt, "delay": 0})
                tgt = _e(cond, "p:tgtEl")
                _e(tgt, "p:sldTgt")
    else:
        orig_pos = None
        timing = etree.Element(qn("p:timing"))
        tnlst = _e(timing, "p:tnLst")
        par = _e(tnlst, "p:par")
        root = _e(par, "p:cTn", {"id": 1, "dur": "indefinite",
                                 "restart": "never", "nodeType": "tmRoot"})
        child = _e(root, "p:childTnLst")
        seq = _e(child, "p:seq", {"concurrent": "1", "nextAc": "seek"})
        seqtn = _e(seq, "p:cTn", {"id": 2, "dur": "indefinite",
                                  "nodeType": "mainSeq"})
        seqchild = _e(seqtn, "p:childTnLst")
        counter[0] = 3
        for tag, evt in (("p:prevCondLst", "onPrevClick"),
                         ("p:nextCondLst", "onClick")):
            lst = _e(seq, tag)
            cond = _e(lst, "p:cond", {"evt": evt, "delay": 0})
            tgt = _e(cond, "p:tgtEl")
            _e(tgt, "p:sldTgt")
    for idx, spid in enumerate(spids):
        node = "withEffect" if idx == 0 else "afterEffect"
        delay = 250 if idx == 0 else 200
        gpar = _e(seqchild, "p:par")
        ctn = _e(gpar, "p:cTn", {"id": nid(), "presetID": 10,
                                 "presetClass": "entr", "presetSubtype": 0,
                                 "fill": "hold", "grpId": 0, "nodeType": node})
        st = _e(ctn, "p:stCondLst")
        _e(st, "p:cond", {"delay": delay})
        ch = _e(ctn, "p:childTnLst")
        setel = _e(ch, "p:set")
        cb = _e(setel, "p:cBhvr")
        ctn2 = _e(cb, "p:cTn", {"id": nid(), "dur": 1, "fill": "hold"})
        st2 = _e(ctn2, "p:stCondLst")
        _e(st2, "p:cond", {"delay": 0})
        tgt = _e(cb, "p:tgtEl")
        _e(tgt, "p:spTgt", {"spid": spid})
        anl = _e(cb, "p:attrNameLst")
        an = _e(anl, "p:attrName")
        an.text = "style.visibility"
        to = _e(setel, "p:to")
        _e(to, "p:strVal", {"val": "visible"})
        ae = _e(ch, "p:animEffect", {"transition": "in", "filter": "fade"})
        cb2 = _e(ae, "p:cBhvr")
        ctn3 = _e(cb2, "p:cTn", {"id": nid(), "dur": 700})
        st3 = _e(ctn3, "p:stCondLst")
        _e(st3, "p:cond", {"delay": 0})
        tgt2 = _e(cb2, "p:tgtEl")
        _e(tgt2, "p:spTgt", {"spid": spid})
    if orig_pos is not None:
        # Move our entrance groups ahead of the pre-existing groups so they
        # auto-play on slide entry; the video stays click-to-play.
        children = list(seqchild)
        ours = children[orig_pos:]
        for o in ours:
            seqchild.remove(o)
        for j, o in enumerate(ours):
            seqchild.insert(j, o)
    elif merged_video is not None:
        if merged_video.getparent() is not None:
            merged_video.getparent().remove(merged_video)
        vpar = _e(seqchild, "p:par")
        vctn = _e(vpar, "p:cTn", {"id": nid(), "fill": "hold"})
        vst = _e(vctn, "p:stCondLst")
        vcond = _e(vst, "p:cond", {"delay": "indefinite", "evt": "onClick"})
        vtgt = _e(vcond, "p:tgtEl")
        _e(vtgt, "p:sldTgt")
        vchild = _e(vctn, "p:childTnLst")
        vchild.append(merged_video)
    if timing is not None:
        sld = slide._element
        ext = sld.find(qn("p:extLst"))
        if ext is not None:
            ext.addprevious(timing)
        else:
            sld.append(timing)


doc = pymupdf.open(PDF)
toc_titles = [t for _, t, _ in doc.get_toc()]
print("PDF pages:", len(doc))

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height
IN = 13.333 / 960.0

problem_videos = {5: 1, 9: 2, 13: 3}      # PDF page number -> topic
vx = 54 / 960 * 13.333 + 0.07
vy = 400 / 540 * 7.5 + 0.07
vw = 500 / 960 * 13.333 - 0.14
vh = 76 / 540 * 7.5 - 0.14

slide_titles = []
# Slide 1: title film
s1 = prs.slides.add_slide(blank)
s1.shapes.add_movie("mini-project-pdf/videos/title-film.mp4", 0, 0,
                    width=SW, height=SH,
                    poster_frame_image="mini-project-pdf/videos/title-poster.jpg",
                    mime_type="video/mp4")
slide_titles.append("Title Film (opening reveal)")
add_transition(s1, "fade", {"thruBlk": "1"})
try:
    s1.notes_slide.placeholders[1].text = (
        "OPENING: Click the title to play the 10s launch film, let it fade "
        "out, then advance. Elements on later slides animate in automatically.")
except Exception as e:
    print("notes s1 skipped:", e)

for pno in range(2, len(doc) + 1):
    page = doc[pno - 1]
    pix = page.get_pixmap(dpi=DPI)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    elements = ELEMENTS.get(pno, [])
    # background: page image with element areas painted over
    bg = img.copy()
    db = ImageDraw.Draw(bg)
    for (x0, y0, x1, y1, col) in elements:
        db.rectangle([x0 * S - 3, y0 * S - 3, x1 * S + 3, y1 * S + 3], fill=col)
    bg_path = f"{WORK}/bg{pno:02d}.jpg"
    bg.save(bg_path, quality=88)
    slide = prs.slides.add_slide(blank)
    slide.shapes.add_picture(bg_path, 0, 0, width=SW, height=SH)
    spids = []
    for j, (x0, y0, x1, y1, col) in enumerate(elements):
        crop = img.crop((int(x0 * S), int(y0 * S), int(x1 * S), int(y1 * S)))
        cp = f"{WORK}/crop{pno:02d}_{j}.jpg"
        crop.save(cp, quality=90)
        shp = slide.shapes.add_picture(cp, Inches(x0 * IN), Inches(y0 * IN),
                                       Inches((x1 - x0) * IN),
                                       Inches((y1 - y0) * IN))
        spids.append(shp.shape_id)
    if pno in problem_videos:
        n = problem_videos[pno]
        slide.shapes.add_movie(
            f"mini-project-pdf/videos/topic{n}-problem.mp4",
            Inches(vx), Inches(vy), Inches(vw), Inches(vh),
            poster_frame_image=f"mini-project-pdf/videos/topic{n}-poster.jpg",
            mime_type="video/mp4")
    if pno in TRANSITIONS:
        kind, attrs = TRANSITIONS[pno]
        add_transition(slide, kind, attrs)
    add_animations(slide, spids)
    title = toc_titles[pno - 1] if pno - 1 < len(toc_titles) else f"Slide {pno}"
    slide_titles.append(title)
    try:
        extra = ""
        if pno in problem_videos:
            extra = (f" Click the video panel to play the Topic "
                     f"{problem_videos[pno]} problem explainer (14s).")
        slide.notes_slide.placeholders[1].text = (
            f"{title} - S.Y. B.Tech AIML Mini Project, "
            f"slide {len(slide_titles)} of {len(doc)}.{extra}")
    except Exception as e:
        print(f"notes skipped p{pno}: {e}")
    print(f" p{pno} {title}: {len(spids)} animated elements")

cp = prs.core_properties
cp.title = "S.Y. B.Tech AIML - Mini Project Topic Selection"
cp.author = "Universal SkillTech University - Dept. of AIML"
cp.subject = ("Animated launch-style presentation: title film, staggered "
              "entrance animations, slide transitions, embedded videos")
prs.save(PPTX)
print("written:", PPTX, round(os.path.getsize(PPTX) / 1024 / 1024, 2), "MB")
print("slides:", len(slide_titles))
with zipfile.ZipFile(PPTX) as z:
    media = [n for n in z.namelist() if n.startswith("ppt/media/") and n.endswith(".mp4")]
    print("embedded mp4s:", media)
