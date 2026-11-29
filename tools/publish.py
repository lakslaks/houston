"""Publish thinking-tools agent items, rebuild the four indexes, and export the agent folder."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*$")
DOMAIN_ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*(\.[a-z0-9][a-z0-9-]*)?$")
SKILL_TOKEN = re.compile(r"^@@([a-z0-9-]+)$")
PERSPECTIVE_TOKEN = re.compile(r"^//([a-z0-9-]+)(?::([1-5]))?(?:=(assess|recommend|both))?$")
MODES = {"assess", "recommend", "neutral"}
FOLLOWUP = {"on", "off"}
DEFAULT_MAX_STEPS = 4
MAX_STEPS_CEILING = 6
FOLDER_LIMIT = 100


@dataclass(frozen=True)
class Kind:
    """How one kind of item is placed, indexed and exported."""

    folder: str
    required: tuple[str, ...]
    index_columns: tuple[str, ...] = ()
    index_fields: tuple[str, ...] = ()
    index_note: str = ""
    exported: bool = True
    shared: bool = False


KINDS = {
    "skill": Kind(
        "skills", ("id", "use_when", "mode"),
        ("@@name", "use when", "mode"), ("use_when", "mode"),
        "Load when the message has `@@` or a template uses a skill. Files: `skill.<name>`; "
        "if a file is missing, the use-when line is the skill. Mode is what a perspective does "
        "on this skill when nothing else sets it (neutral: context decides).",
    ),
    "perspective": Kind(
        "perspectives", ("id", "lens"),
        ("//name", "lens", "base domain"), ("lens", "base_domain"),
        "Load when the message has `//`, a template uses a perspective, or inference runs. "
        "Files: `perspective.<name>`; if a file is missing, the lens line is the perspective. "
        "Its base domain loads whenever it is used.",
    ),
    "domain": Kind(
        "domains", ("id", "aliases"),
        ("[id]", "parent", "axis", "aliases"), ("parent", "axis", "aliases"),
        "Load when the message has `[ ]`, a template sets a domain, or a perspective has a base domain. "
        "Files: `domain.<id>`. A variant `<base>.<variant>` holds only additions and overrides; "
        "aliases identify variants (policy.domains).",
        shared=True,
    ),
    "template": Kind(
        "templates", ("id", "use_when", "expression"),
        ("#name", "use when", "expression", "domain", "max-steps", "followup"),
        ("use_when", "expression", "domain", "max_steps", "followup"),
        "Load when the message has `#`. A template is its row; there is no template file. "
        "Expression: steps joined by `>` (pipe) and `+` (side by side, binds tighter); a step is a "
        "skill with optional perspectives, or perspectives alone. Settings apply to every step; "
        "blank means default (max-steps 4, followup off).",
        exported=False, shared=True,
    ),
    "policy": Kind("policies", ("id",), shared=True),
}


class PublishError(Exception):
    """An item that cannot be published."""


@dataclass
class Item:
    """One source or published item."""

    path: Path
    meta: dict[str, str]
    body: str
    text: str
    notes: list[str] = field(default_factory=list)

    @property
    def kind(self) -> str:
        """Return the item's kind."""
        return self.meta["kind"]

    @property
    def key(self) -> str:
        """Return the retrieval key, which is also the exported file name."""
        return f"{self.kind}.{self.meta['id']}"


def parse(path: Path) -> Item:
    """Read a file into its frontmatter and body."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise PublishError(f"{path}: must start with a '---' frontmatter block")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise PublishError(f"{path}: frontmatter is not closed with '---'") from exc

    meta = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise PublishError(f"{path}: frontmatter line has no ':': {line!r}")
        meta[key.strip().lower().replace(" ", "_").replace("-", "_")] = value.strip()

    body = "\n".join(lines[end + 1:]).strip() + "\n"
    return Item(path, meta, body, text)


def parse_expression(expr: str) -> list[list[list[str]]]:
    """Split a template expression into groups of steps of tokens, or raise."""
    groups: list[list[list[str]]] = [[[]]]
    for token in expr.split():
        if token in (">", "+"):
            if not groups[-1][-1]:
                raise PublishError(f"operator {token!r} without a step before it")
            if token == ">":
                groups.append([[]])
            else:
                groups[-1].append([])
        else:
            groups[-1][-1].append(token)
    if not groups[-1][-1]:
        raise PublishError("expression ends with an operator")

    for group in groups:
        for step in group:
            tokens = step[1:] if SKILL_TOKEN.match(step[0]) else step
            for token in tokens:
                if not PERSPECTIVE_TOKEN.match(token):
                    raise PublishError(
                        f"token {token!r} is not allowed: use @@skill first, then "
                        "//perspective[:weight][=mode]; no text, depth, #templates, [domains] or ( )"
                    )
    return groups


def validate(item: Item) -> None:
    """Raise if the item's frontmatter or body breaks its kind's contract."""
    meta, where = item.meta, item.path
    if meta.get("kind") not in KINDS:
        raise PublishError(f"{where}: kind must be one of {sorted(KINDS)}")
    kind = KINDS[meta["kind"]]

    missing = [name for name in kind.required if not meta.get(name)]
    if missing:
        raise PublishError(f"{where}: missing {', '.join(missing)}")
    if "depth" in meta:
        raise PublishError(f"{where}: depth is no longer used; remove it")

    pattern = DOMAIN_ID_PATTERN if item.kind == "domain" else ID_PATTERN
    if not pattern.match(meta["id"]):
        raise PublishError(f"{where}: id {meta['id']!r} must be lowercase, digits, hyphens")

    if item.kind == "skill":
        if meta["mode"] not in MODES:
            raise PublishError(f"{where}: mode must be one of {sorted(MODES)}")
        if "## Output" not in item.body:
            raise PublishError(f"{where}: skill needs an '## Output' section")

    if item.kind == "perspective":
        for section in ("## Assess", "## Recommend"):
            if section not in item.body:
                raise PublishError(f"{where}: perspective needs a '{section}' section")

    if item.kind == "domain" and "." in meta["id"]:
        parent = meta["id"].rsplit(".", 1)[0]
        if meta.get("parent", parent) != parent:
            raise PublishError(f"{where}: parent must be {parent!r}")
        meta["parent"] = parent

    if item.kind == "template":
        try:
            groups = parse_expression(meta["expression"])
        except PublishError as exc:
            raise PublishError(f"{where}: {exc}") from exc
        if meta.get("followup") and meta["followup"] not in FOLLOWUP:
            raise PublishError(f"{where}: followup must be on or off")
        limit = DEFAULT_MAX_STEPS
        if meta.get("max_steps"):
            if not meta["max_steps"].isdigit() or not 1 <= int(meta["max_steps"]) <= MAX_STEPS_CEILING:
                raise PublishError(f"{where}: max-steps must be 1 to {MAX_STEPS_CEILING}")
            limit = int(meta["max_steps"])
        steps = sum(len(group) for group in groups)
        if steps > limit:
            raise PublishError(f"{where}: {steps} steps exceed max-steps {limit}")

    for name in kind.index_fields:
        if "|" in meta.get(name, ""):
            raise PublishError(f"{where}: {name} must not contain '|'")


def destination(root: Path, item: Item) -> Path:
    """Return where an item lives in the source tree."""
    return root / KINDS[item.kind].folder / f"{item.meta['id']}.md"


def load_all(root: Path) -> list[Item]:
    """Parse and validate every item in the source tree."""
    items = []
    for kind in KINDS.values():
        for path in sorted((root / kind.folder).glob("*.md")):
            item = parse(path)
            validate(item)
            items.append(item)
    return items


def headings(text: str) -> list[str]:
    """Return the level-2 and deeper headings of a body, in order."""
    return [line.strip() for line in text.splitlines() if line.startswith("##")]


def check(items: list[Item]) -> list[str]:
    """Return cross-item problems: duplicates and references."""
    notes = []
    seen: dict[str, Item] = {}
    for item in items:
        if item.key in seen:
            notes.append(f"duplicate {item.key}: {item.path} and {seen[item.key].path}")
        seen[item.key] = item

    names = {kind: {i.meta["id"] for i in items if i.kind == kind} for kind in KINDS}
    for item in items:
        meta = item.meta
        if item.kind == "domain" and meta.get("parent") and meta["parent"] not in names["domain"]:
            notes.append(f"{item.key}: parent {meta['parent']} not found")
        if item.kind == "perspective" and meta.get("base_domain") not in (None, "", *names["domain"]):
            notes.append(f"{item.key}: base domain {meta['base_domain']} not found")
        if item.kind == "template":
            notes += template_refs(item, names)
    return notes


def template_refs(item: Item, names: dict[str, set[str]]) -> list[str]:
    """Check that a template's skills, perspectives and domain exist."""
    notes = []
    for group in parse_expression(item.meta["expression"]):
        for step in group:
            for token in step:
                match = SKILL_TOKEN.match(token) or PERSPECTIVE_TOKEN.match(token)
                kind = "skill" if token.startswith("@@") else "perspective"
                if match.group(1) not in names[kind]:
                    notes.append(f"{item.key}: {token} not found")
    domain = item.meta.get("domain")
    if domain and domain not in names["domain"]:
        notes.append(f"{item.key}: domain {domain} not found")
    return notes


def compare(items: list[Item], other: list[Item], other_root: Path) -> list[str]:
    """Report drift against the sibling agent: shared files, index lines, headings, coverage."""
    notes = []
    mine = {i.key: i for i in items}
    theirs = {i.key: i for i in other}
    for key in sorted(mine.keys() ^ theirs.keys()):
        where = "here" if key in mine else f"only in {other_root}"
        notes.append(f"{key}: {where}")
    for key in sorted(mine.keys() & theirs.keys()):
        a, b = mine[key], theirs[key]
        kind = KINDS[a.kind]
        if kind.shared:
            if a.text != b.text:
                notes.append(f"{key}: shared file differs")
            continue
        for name in kind.index_fields:
            if a.meta.get(name) != b.meta.get(name):
                notes.append(f"{key}: {name} differs")
        if headings(a.body) != headings(b.body):
            notes.append(f"{key}: headings differ")
    return notes


def index_rows(items: list[Item], kind_name: str) -> list[list[str]]:
    """Build the sorted index rows for one kind."""
    kind = KINDS[kind_name]
    domains = {i.meta["id"]: i.meta for i in items if i.kind == "domain"}
    rows = []
    for item in items:
        if item.kind != kind_name:
            continue
        meta = dict(item.meta)
        if kind_name == "domain" and not meta.get("axis") and meta.get("parent"):
            meta["axis"] = domains.get(meta["parent"], {}).get("axis", "")
        rows.append([meta["id"]] + [meta.get(name) or "—" for name in kind.index_fields])
    return sorted(rows, key=lambda row: row[0].lower())


def render_index(items: list[Item], kind_name: str) -> str:
    """Render one kind's index, alphabetical."""
    kind = KINDS[kind_name]
    lines = [f"# {kind.folder.capitalize()} index", kind.index_note, "",
             f"| {' | '.join(kind.index_columns)} |", "|" + "---|" * len(kind.index_columns)]
    lines += [f"| {' | '.join(row)} |" for row in index_rows(items, kind_name)]
    return "\n".join(lines) + "\n"


def write_indexes(root: Path, items: list[Item]) -> list[Path]:
    """Write every index into the indexes folder."""
    folder = root / "indexes"
    folder.mkdir(exist_ok=True)
    written = []
    for kind_name, kind in KINDS.items():
        if kind.index_columns:
            path = folder / f"{kind.folder}.index.md"
            path.write_text(render_index(items, kind_name), encoding="utf-8")
            written.append(path)
    return written


def export(root: Path, items: list[Item], indexes: list[Path]) -> list[Path]:
    """Write the flat agent folder: indexes plus every exported item, named by key."""
    out = root / "dist" / "agent"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    written = []
    for path in indexes:
        written.append(Path(shutil.copy(path, out / path.name)))
    for item in items:
        if KINDS[item.kind].exported:
            target = out / f"{item.key}.md"
            target.write_text(item.text, encoding="utf-8")
            written.append(target)

    if len(written) > FOLDER_LIMIT:
        raise PublishError(f"{len(written)} files exceed the folder limit of {FOLDER_LIMIT}")
    return written


def publish(sources: list[Path], root: Path, dry_run: bool) -> tuple[list[Item], int]:
    """Validate sources and copy them into place; return the valid ones and the failure count."""
    valid, failed = [], 0
    for source in sources:
        try:
            item = parse(source)
            validate(item)
        except (PublishError, OSError) as exc:
            print(f"error: {exc}")
            failed += 1
            continue
        target = destination(root, item)
        action = "update" if target.exists() else "create"
        print(f"{action}: {target.relative_to(root)}  ({item.key})")
        valid.append(item)
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(item.text, encoding="utf-8")
    return valid, failed


def main() -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="*", type=Path, help="source files to publish")
    parser.add_argument("--root", type=Path, default=Path("."), help="agent folder")
    parser.add_argument("--dry-run", action="store_true", help="validate and report only")
    parser.add_argument("--export", action="store_true", help="also build dist/agent")
    parser.add_argument("--compare", type=Path, metavar="SIBLING", help="report drift against a sibling agent folder")
    parser.add_argument("--mirror", type=Path, metavar="AGENT", help="after export, copy dist/agent into another agent folder")
    args = parser.parse_args()

    sources, failed = publish(args.sources, args.root, args.dry_run)
    try:
        items = load_all(args.root)
    except PublishError as exc:
        print(f"error: {exc}")
        return 1
    if args.dry_run:
        pending = {item.key for item in sources}
        items = [item for item in items if item.key not in pending] + sources

    for note in check(items):
        print(f"warning: {note}")
    if args.compare:
        try:
            other = load_all(args.compare)
        except PublishError as exc:
            print(f"error: sibling: {exc}")
            return 1
        drift = compare(items, other, args.compare)
        for note in drift:
            print(f"drift: {note}")
        print(f"compare: {len(drift)} differences with {args.compare}")
    if args.dry_run:
        print("dry run: nothing written")
        return 1 if failed else 0

    indexes = write_indexes(args.root, items)
    print(f"indexes: {len(indexes)} files, {len(items)} items")
    if args.export:
        try:
            written = export(args.root, items, indexes)
        except PublishError as exc:
            print(f"error: {exc}")
            return 1
        print(f"export: dist/agent, {len(written)} files")
        if args.mirror:
            target = args.mirror / "dist" / "agent"
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(args.root / "dist" / "agent", target)
            print(f"mirror: {target}, {len(written)} files")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
