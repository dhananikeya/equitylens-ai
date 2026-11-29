"""Conservative 10-K Item 1A extraction prototype. No network or paid APIs."""
from html.parser import HTMLParser
import re

MAX_BYTES = 20_000_000
MAX_SECTION = 120_000

class FilingText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skipped = []
    def handle_starttag(self, tag, attrs):
        if tag in {"script","style","ix:hidden","head"}:
            self.skipped.append(tag)
        if not self.skipped and tag in {"p","div","br","h1","h2","h3","h4","tr","li"}:
            self.parts.append("\n")
    def handle_endtag(self, tag):
        if self.skipped:
            if tag == self.skipped[-1]:
                self.skipped.pop()
            return
        if tag in {"p","div","h1","h2","h3","h4","tr","li"}:
            self.parts.append("\n")
    def handle_data(self, data):
        if not self.skipped:
            self.parts.append(data)

def extract_risk_factors(html):
    if not isinstance(html,str) or len(html.encode("utf-8")) > MAX_BYTES:
        raise ValueError("Filing must be HTML within the size limit.")
    parser = FilingText()
    parser.feed(html)
    parser.close()
    lines = [re.sub(r"\s+", " ", p).strip() for p in "".join(parser.parts).splitlines()]
    lines = [p for p in lines if p]
    starts = []
    ends = []
    for i in range(len(lines)):
        # Support headings divided into adjacent HTML elements.
        for width in (1,2,3):
            if i+width > len(lines):
                continue
            heading = " ".join(lines[i:i+width])
            if re.fullmatch(r"item\s*1a[.\s:–—-]*risk factors[.\s]*", heading, re.I):
                starts.append((i,i+width))
                break
        if re.match(r"^item\s*(?:1b|1c|2)\b", lines[i], re.I):
            ends.append(i)
    candidates = {}
    for first, start in starts:
        end = next((j for j in ends if j >= start), None)
        if end is None:
            continue
        body = "\n\n".join(lines[start:end])
        # Reject table-of-contents entries and very short ambiguous matches.
        if 500 <= len(body) <= MAX_SECTION:
            candidates[(start,end)] = body
    if len(candidates) != 1:
        return {"status":"review_required","text":None,"reason":"No unique bounded Item 1A section found; inspect the original filing."}
    (start,end), body = next(iter(candidates.items()))
    return {"status":"extracted","section":"10-K Item 1A Risk Factors","text":body,"start_line":start+1,"end_line":end,"method":"Normalized visible HTML text; heading-bounded extraction; not a materiality judgment."}
