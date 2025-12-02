import sys
from pathlib import Path

import pymupdf
from pymupdf import Page, Rect


def text_by_rect(page: Page, rect: Rect) -> str:
    clip = page.get_text(clip=rect)
    if isinstance(clip, str):
        return clip.strip()
    return ""


# https://github.com/pymupdf/PyMuPDF/issues/1745
# https://github.com/pymupdf/PyMuPDF/blob/d19bdbb37c7c8979e97ee6a2dd2ec9d6edf78d2b/src_classic/utils.py#L4276
def extract_js(path: str) -> None:
    doc = pymupdf.Document(path)

    print(doc.has_annots())
    print(doc.has_links())
    for i in range(doc.page_count):
        print("---")
        page = doc[i]
        for xref, _, _ in page.annot_xrefs(): # page.get_links()でlinkを取れない。イレギュラーな埋め込み方をしている？
            xref_keys = doc.xref_get_keys(xref)
            if "Rect" in xref_keys:
                val = doc.xref_get_key(xref, "Rect")
                if val[0] == "array":
                    rect = val[1][1:-1].split(" ")
                    rect = [float(n) for n in rect]
                    print(rect)
                    print(text_by_rect(page, rect))

    # for xref in range(1, doc.xref_length()):
    #     if doc.xref_get_key(xref, "S")[1] == "/JavaScript":
    #         js = doc.xref_get_key(xref, "JS")
    #         print(js, xref)


if __name__ == "__main__":
    args = sys.argv
    if 1 < len(args):
        p = args[1]
        if Path(p).exists():
            extract_js(p)
