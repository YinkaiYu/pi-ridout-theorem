#!/usr/bin/env python3
"""Export the TeX article as HTML and GitHub Markdown using its PDF numbering.

Run python3 scripts/export_paper.py or pass --build-dir to reuse the aux and
bbl files from a completed LaTeX build. No Python packages are required.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from html import escape
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata

PAPER = Path(__file__).resolve().parents[1] / "paper"
BT = chr(96)


def group(s, i, left="{", right="}"):
    if s[i:i+1] != left:
        raise ValueError(f"Expected {left} at {s[i:i+35]!r}")
    level = 1
    for j in range(i + 1, len(s)):
        if s[j] in (left, right) and s[j-1] != "\\":
            level += 1 if s[j] == left else -1
            if not level:
                return s[i+1:j], j+1
    raise ValueError(f"Unclosed group at {s[i:i+35]!r}")


def argument(s, command):
    return group(s, s.index(command + "{") + len(command))[0]


def expanded(path, stack=()):
    path = path.resolve()
    if path in stack or not path.is_relative_to(PAPER):
        raise ValueError(f"Invalid input {path}")
    s = re.sub(r"(?<!\\)%[^\n]*\n", "", path.read_text(encoding="utf-8"))
    return re.sub(r"\\input\{([^}]+)\}", lambda m: expanded(
        (path.parent / m[1]).with_suffix(".tex"), (*stack, path)), s)


def build_aux(directory):
    env = os.environ.copy()
    env["BIBINPUTS"] = str(PAPER) + os.pathsep + env.get("BIBINPUTS", "")
    tex = ["pdflatex", "-interaction=batchmode", "-halt-on-error",
           "-output-directory=" + str(directory), "main.tex"]
    for cmd, cwd in [(tex, PAPER), (["bibtex", "main"], directory), (tex, PAPER), (tex, PAPER)]:
        proc = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
        if proc.returncode:
            log = directory / ("main.blg" if cmd[0] == "bibtex" else "main.log")
            diagnostic = log.read_text(errors="replace")[-2500:] if log.exists() else proc.stdout
            raise RuntimeError(f"{cmd[0]} failed:\n{diagnostic}")


def anchor(key):
    if not re.fullmatch(r"[a-zA-Z0-9:-]+", key):
        raise ValueError(f"Unsupported anchor {key!r}")
    return key.replace(":", "-").lower()


@dataclass
class Block:
    kind: str
    body: str = ""
    ident: str = ""
    number: str = ""


TOKEN = re.compile(
    r"\n[ \t]*\n|\\(?:section\*?|subsection|paragraph)(?=\{)|\\\[|"
    r"\\(?:begin|end)\{[^}]+\}|\\item\b|\\bibliography(?=\{)|"
    r"\\bibliographystyle(?=\{)|\\maketitle\b"
)
LABEL = re.compile(r"\s*\\label\{([^}]+)\}")
STATEMENTS = {"theorem", "proposition", "corollary", "lemma", "definition", "remark"}


def article_blocks(source, labels):
    s = source.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
    blocks = []
    section = subsection = 0
    i = 0
    while i < len(s):
        m = TOKEN.search(s, i)
        end = m.start() if m else len(s)
        if s[i:end].strip():
            blocks.append(Block("prose", s[i:end].strip()))
        if not m:
            break
        tok, i = m[0], m.end()
        if tok.isspace() or tok == r"\maketitle":
            continue
        if tok in (r"\bibliographystyle", r"\bibliography"):
            _, i = group(s, i)
            if tok == r"\bibliography":
                blocks.append(Block("section", "References", "paper-references"))
            continue
        if tok in (r"\section", r"\section*", r"\subsection", r"\paragraph"):
            title, i = group(s, i)
            label = LABEL.match(s, i)
            num = ""
            if tok == r"\section":
                section += 1
                subsection = 0
                num = str(section)
            elif tok == r"\subsection":
                subsection += 1
                num = f"{section}.{subsection}"
            ident = label[1] if label else ("section-" + num.replace(".", "-") if num else "")
            if label:
                i = label.end()
                if labels[label[1]] != num:
                    raise ValueError(f"Section numbering mismatch for {label[1]}")
            if tok == r"\section*" and not ident:
                ident = "paper-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            blocks.append(Block(tok.lstrip("\\").rstrip("*"), title, ident, num))
            continue
        if tok in (r"\[", r"\begin{equation}", r"\begin{align*}"):
            close = {r"\[": r"\]", r"\begin{equation}": r"\end{equation}",
                     r"\begin{align*}": r"\end{align*}"}[tok]
            finish = s.index(close, i)
            math = s[i:finish].strip()
            i = finish + len(close)
            ids = LABEL.findall(math)
            math = LABEL.sub("", math).strip()
            if tok == r"\begin{equation}" and len(ids) != 1:
                raise ValueError("Numbered display needs one label")
            if tok == r"\begin{align*}":
                math = r"\begin{aligned}" + "\n" + math + "\n" + r"\end{aligned}"
            blocks.append(Block("display", math, ids[0] if ids else "", labels[ids[0]] if ids else ""))
            continue
        if tok == r"\item":
            blocks.append(Block("item"))
            continue
        env = tok.split("{", 1)[1][:-1]
        opening = tok.startswith(r"\begin")
        if env in STATEMENTS:
            if opening:
                name = env.capitalize()
                if s[i:i+1] == "[":
                    optional, i = group(s, i, "[", "]")
                    name += " (" + optional + ")"
                label = LABEL.match(s, i)
                if not label:
                    raise ValueError(f"Missing label on {env}")
                i = label.end()
                blocks.append(Block("statement", name, label[1], labels[label[1]]))
            else:
                blocks.append(Block("endstatement"))
        elif env == "proof":
            name = "Proof"
            if opening and s[i:i+1] == "[":
                name, i = group(s, i, "[", "]")
            blocks.append(Block("proof" if opening else "endproof", name))
        elif env in ("enumerate", "abstract"):
            blocks.append(Block(env if opening else "end" + env))
        else:
            raise ValueError(f"Unsupported block command {tok}")
    return blocks


def bibliography(bbl, numbers):
    entries = re.split(r"\\bibitem\{([^}]+)\}", bbl.split(r"\end{thebibliography}")[0])[1:]
    result = []
    for n, (key, text) in enumerate(zip(entries[::2], entries[1::2]), 1):
        if numbers[key] != str(n):
            raise ValueError(f"Bibliography number mismatch for {key}")
        result.append(Block("bib", text.strip(), "bib-" + key, str(n)))
    if len(result) != len(numbers):
        raise ValueError("Bibliography differs from aux")
    return result


class Renderer:
    def __init__(self, html, labels, citations):
        self.html, self.labels, self.citations = html, labels, citations
        self.targets, self.links = [], []
        self.toc = []

    def link(self, dest, caption):
        if dest.startswith("#"):
            self.links.append(dest[1:])
        if self.html:
            return f'<a href="{escape(dest, quote=True)}">{caption}</a>'
        return f"[{caption}]({dest})"

    def text(self, s):
        if self.html:
            return escape(s, quote=False)
        return re.sub(r"([\\<*_\[\]])", r"\\\1", s)

    def inline(self, tex):
        tex = re.sub(r"\s+", " ", tex.replace(r"\newblock", " "))
        out = []
        i = 0
        while i < len(tex):
            if tex.startswith(r"\(", i) or tex[i] == "$":
                delim = r"\)" if tex[i] == "\\" else "$"
                i += 2 if tex[i] == "\\" else 1
                j = tex.index(delim, i)
                math = tex[i:j]
                out.append((r"\(" + escape(math, quote=False) + r"\)") if self.html
                           else "$" + BT + math + BT + "$")
                i = j + len(delim)
            elif tex[i] == "{":
                sub, i = group(tex, i)
                if sub.startswith(r"\em "):
                    out.append(self.style("em", self.inline(sub[4:])))
                else:
                    out.append(self.inline(sub))
            elif tex[i] == "\\":
                cmd = re.match(r"\\([a-zA-Z]+|.)", tex[i:])[1]
                i += 1 + len(cmd)
                if cmd in ("ref", "eqref", "cite"):
                    note = ""
                    if tex[i:i+1] == "[":
                        note, i = group(tex, i, "[", "]")
                    key, i = group(tex, i)
                    if cmd == "cite":
                        refs = [self.link("#" + anchor("bib-" + k), self.citations[k])
                                for k in map(str.strip, key.split(","))]
                        out.append("[" + ", ".join(refs) + (", " + self.inline(note) if note else "") + "]")
                    else:
                        n = self.labels[key]
                        out.append(self.link("#" + anchor(key), "(" + n + ")" if cmd == "eqref" else n))
                elif cmd in ("textbf", "emph", "textit", "texttt", "texorpdfstring", "href", "url"):
                    val, i = group(tex, i)
                    if cmd == "href":
                        desc, i = group(tex, i)
                        out.append(self.link(val, self.inline(desc)))
                    elif cmd == "url":
                        out.append(self.link(val, self.text(val)))
                    elif cmd == "texorpdfstring":
                        _, i = group(tex, i)
                        out.append(self.inline(val))
                    elif cmd == "texttt":
                        literal = val.replace(r"\_", "_")
                        out.append("<code>" + escape(literal) + "</code>" if self.html else BT + literal + BT)
                    else:
                        out.append(self.style("strong" if cmd == "textbf" else "em", self.inline(val)))
                elif cmd in ("v", "'", '"', "^", BT):
                    if tex[i] == "{":
                        ch, i = group(tex, i)
                    else:
                        ch, i = tex[i], i + 1
                    accent = {"v": "\u030c", "'": "\u0301", '"': "\u0308", "^": "\u0302", BT: "\u0300"}[cmd]
                    out.append(unicodedata.normalize("NFC", ch + accent))
                elif cmd == "newblock":
                    out.append(" ")
                elif cmd in ("_", "%", "&", "#"):
                    out.append(self.text(cmd))
                else:
                    raise ValueError(f"Unsupported prose command \\{cmd} near {tex[max(0,i-30):i+30]!r}")
            else:
                m = re.match(r"[^{\\$]+", tex[i:])
                val = m[0].replace("~", "\u00a0").replace("---", "—").replace("--", "–")
                val = val.replace(BT * 2, "“").replace("''", "”").replace(BT, "‘").replace("'", "’")
                out.append(self.text(val))
                i += len(m[0])
        return "".join(out)

    def style(self, tag, contents):
        if self.html:
            return f"<{tag}>{contents}</{tag}>"
        mark = "**" if tag == "strong" else "*"
        return mark + contents + mark

    def block(self, b):
        h = self.html
        ident = anchor(b.ident) if b.ident else ""
        if ident:
            self.targets.append(ident)
        attr = f' id="{ident}"' if ident else ""
        a = f'<a id="{ident}"></a>\n\n' if ident and not h else ""
        if b.kind in ("section", "subsection", "paragraph"):
            level = {"section": 2, "subsection": 3, "paragraph": 4}[b.kind]
            label = (b.number + " " if b.number else "") + self.inline(b.body)
            if b.kind == "section":
                self.toc.append((ident, label))
            return f"<h{level}{attr}>{label}</h{level}>" if h else a + "#"*level + " " + label
        if b.kind == "prose":
            t = self.inline(b.body)
            return "<p>" + t + "</p>" if h else t
        if b.kind == "display":
            math = b.body + (r"\tag{" + b.number + "}" if b.number else "")
            if h:
                return f'<div class="display"{attr}>\\[\n' + escape(math, quote=False) + "\n\\]</div>"
            return a + "$$\n" + math + "\n$$"
        if b.kind == "statement":
            t = self.inline(b.body) + " " + b.number + "."
            return f'<section class="statement"{attr}><p><strong>{t}</strong></p>' if h else a + "**" + t + "**"
        if b.kind == "endstatement":
            return "</section>" if h else ""
        if b.kind == "proof":
            t = self.inline(b.body) + "."
            return '<div class="proof"><p><em>' + t + "</em></p>" if h else "*" + t + "*"
        if b.kind == "endproof":
            return '<p class="qed" aria-label="End of proof">□</p></div>' if h else "□"
        if b.kind == "abstract":
            return '<section class="abstract"><h2>Abstract</h2>' if h else "## Abstract"
        if b.kind == "endabstract":
            return "</section>" if h else ""
        if b.kind == "bib":
            return (f'<p class="bib"{attr}><strong>[{b.number}]</strong> ' + self.inline(b.body) + "</p>"
                    if h else a + f"**[{b.number}]** " + self.inline(b.body))
        raise ValueError(b)

    def render(self, blocks):
        rendered = []
        i = 0
        while i < len(blocks):
            b = blocks[i]
            i += 1
            if b.kind == "enumerate":
                items = []
                while blocks[i].kind != "endenumerate":
                    if blocks[i].kind != "item":
                        raise ValueError("Unexpected list content")
                    i += 1
                    parts = []
                    while blocks[i].kind not in ("item", "endenumerate"):
                        parts.append(self.block(blocks[i]))
                        i += 1
                    text = "\n\n".join(parts)
                    items.append("<li>" + text + "</li>" if self.html else
                                 f"{len(items)+1}. " + text.replace("\n", "\n   "))
                i += 1
                rendered.append("<ol>" + "\n".join(items) + "</ol>" if self.html else "\n".join(items))
            else:
                rendered.append(self.block(b))
        return "\n\n".join(filter(None, rendered))

    def verify(self):
        duplicates = [k for k, n in Counter(self.targets).items() if n > 1]
        missing = (set(self.links) | {anchor(k) for k in self.labels}) - set(self.targets)
        if duplicates or missing:
            raise ValueError(f"Duplicate identifiers {duplicates}, missing targets {sorted(missing)}")


CSS = """
:root { color-scheme:light dark; --ink:#202422; --page:#fffefa; --link:#225772; --line:#cad0ca }
@media(prefers-color-scheme:dark) { :root { --ink:#e7e7df; --page:#181c1b; --link:#93c6de; --line:#59615c } }
* { box-sizing:border-box } body { background:var(--page); color:var(--ink); margin:auto; padding:2.5rem 1.3rem 5rem;
max-width:54rem; font:1.12rem/1.62 Georgia,'Times New Roman',serif } a { color:var(--link); text-underline-offset:.15em }
h1,h2,h3,h4 { line-height:1.2; text-wrap:balance } h1 { font-size:clamp(2.2rem,5vw,3.45rem); margin:.6em 0 .4em }
h2 { margin:2em 0 .65em } h3 { margin:1.6em 0 .5em } h4 { margin-bottom:.25em }
header,nav { border-bottom:1px solid var(--line); padding-bottom:1rem }
nav { margin:1.5rem 0; font-size:.92em } nav ul { padding-left:1.4em }
.byline,.date { margin:.2em 0 } .date { font-size:.92em } .display { overflow-x:auto; overflow-y:hidden }
.statement { border-left:3px solid var(--line); margin:1.4rem 0; padding:0 .2rem 0 1.2rem }
.qed { text-align:right; margin:0 } .bib { padding-left:2.4em; text-indent:-2.4em } code { overflow-wrap:anywhere }
@media print { nav { display:none } body { max-width:none; color:black; background:white } a { color:inherit } }
""".strip()


def exports(directory):
    source = expanded(PAPER / "main.tex")
    aux = (directory / "main.aux").read_text(encoding="utf-8")
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
    citations = dict(re.findall(r"\\bibcite\{([^}]+)\}\{([^}]+)\}", aux))
    blocks = article_blocks(source, labels) + bibliography((directory / "main.bbl").read_text(encoding="utf-8"), citations)
    title = argument(source, r"\title")
    if title.startswith(r"\textbf{"):
        title, _ = group(title, len(r"\textbf"))
    title_text = title.replace(r"$\pi$", "π")
    author = re.split(r"\\\\(?:\[[^\]]+\])?\s*(?:\\small\s*)?", argument(source, r"\author"))
    date = argument(source, r"\date")
    outputs = {}
    for use_html in (False, True):
        r = Renderer(use_html, labels, citations)
        body = r.render(blocks)
        toc = [r.link("#" + id_, label) for id_, label in r.toc]
        r.verify()
        if use_html:
            byline = "<br>".join(r.inline(a) for a in author)
            nav = "<nav aria-label=\"Contents\"><details><summary>Contents</summary><ul>" + "".join(
                "<li>" + link + "</li>" for link in toc) + "</ul></details></nav>"
            outputs["html"] = (
                '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f"<title>{escape(title_text)}</title>\n<style>{CSS}</style>\n"
                '<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>\n'
                f'</head><body><article><header><h1>{r.inline(title)}</h1>\n<p class="byline">{byline}</p>\n'
                f'<p class="date">{r.inline(date)}</p></header>\n{nav}\n{body}\n</article></body></html>\n')
        else:
            outputs["md"] = (f"# {title_text}\n\n" + "  \n".join(r.inline(a) for a in author + [date])
                             + "\n\n**Contents**\n\n" + "\n".join("- " + link for link in toc)
                             + "\n\n" + body + "\n")
    return outputs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-dir", type=Path, help="directory containing the current main.aux and main.bbl")
    p.add_argument("--check", action="store_true", help="compare against existing exports")
    args = p.parse_args()
    if args.build_dir:
        outputs = exports(args.build_dir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            build_aux(Path(tmp))
            outputs = exports(Path(tmp))
    for ext, content in outputs.items():
        path = PAPER / ("main." + ext)
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode():
                raise SystemExit(f"Outdated export: {path}")
        else:
            path.write_bytes(content.encode())
        print(f"{'Checked' if args.check else 'Wrote'} {path.name}")


if __name__ == "__main__":
    main()
