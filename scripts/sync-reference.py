#!/usr/bin/env python3
"""Refresh the checked-in reference from an explicitly pinned Mini-A checkout.

Usage: python3 scripts/sync-reference.py /path/to/snapshot --revision SHA [--check]
No provider calls; the normal Jekyll build does not need this script or Mini-A.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
HELP_FILES = ["mini-a.yaml", "mini-a-web.yaml", "mini-a-worker.yaml",
              "mini-a-ingest.yaml", "mini-a-absorb.yaml", "mini-a-eval.yaml",
              "mini-a-wiki-studio.yaml"]
LABELS = ["Agent job", "Web startup", "Worker startup", "Ingestion job", "Absorption job", "Evaluation test job", "Wiki Studio startup"]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def inventory(source):
    # Evaluate only the literal registries, in the same way as Mini-A's own
    # parameterCoverage.cjs. Never execute the session or load a model.
    session_path = "js/session/mini-a-session.js" if (source / "js/session/mini-a-session.js").exists() else "mini-a-session.js"
    core_path = "js/core/mini-a.js" if (source / "js/core/mini-a.js").exists() else "mini-a.js"
    js = r'''
const fs = require('fs'), vm = require('vm');
const s = fs.readFileSync(process.argv[1], 'utf8');
function literal(start, end, name) {
  const a = s.indexOf(start), b = s.indexOf(end, a);
  if (a < 0 || b < 0) throw new Error('Registry not found: ' + name);
  return vm.runInNewContext(s.slice(a, b) + end + ';' + name, {__: undefined});
}
console.log(JSON.stringify({
  definitions: literal('  var parameterDefinitions = {', '\n  }', 'parameterDefinitions'),
  primary: literal('  var cliPrimaryOptionKeys = {', '\n  }', 'cliPrimaryOptionKeys'),
  groups: literal('  var argumentHelpGroups = [', '\n  ]', 'argumentHelpGroups')
}));
'''
    registries = json.loads(subprocess.check_output(
        ["node", "-e", js, str(source / session_path)], text=True))
    session = (source / session_path).read_text()
    core = (source / core_path).read_text()
    runtime_defaults = {}
    for line_no, line in enumerate(core.splitlines(), 1):
        m = re.search(r'\{ name: "([\w-]+)", type: "(\w+)", default: (.+?) \}', line)
        if m:
            try:
                value = json.loads(m[3]) if m[3] != '__' else None
                runtime_defaults[m[1]] = (m[2], value, line_no)
            except ValueError:
                pass  # Conditional expressions need a reviewed description.
    usage = (source / "USAGE.md").read_text()
    helps = {}
    job_help_lines = {}
    for name, label in zip(HELP_FILES, LABELS):
        job_text = (source / name).read_text()
        doc = yaml.safe_load(job_text)
        help_ = doc.get("help") or next(j["help"] for j in doc["jobs"] if "help" in j)
        helps[label] = {r["name"]: r for r in help_["expects"]}
        for i, text in enumerate(job_text.splitlines(), 1):
            match = re.match(r'^\s*- name\s*:\s*([\w-]+)\s*$', text)
            if match and match[1] in helps[label]:
                job_help_lines.setdefault(match[1], (name, i))
    public = set(registries["definitions"]) | {n for n in registries["primary"] if not n.startswith("-")}
    public.update(n for h in helps.values() for n in h)
    categories = {n: (g["category"], g["subcategory"]) for g in registries["groups"] for n in g["names"]}
    bullets, tables = {}, {}
    for line_no, line in enumerate(usage.splitlines(), 1):
        m = re.match(r"^- \*\*`([\w-]+)`\*\* \((.+?)\): (.+)$", line)
        if m and m[1] in public and m[1] not in bullets:
            spec = m[2]
            default = re.search(r"default:\s*(.+)", spec)
            bullets[m[1]] = {"type": spec.split(",")[0], "description": m[3],
                              "default": default[1] if default else None, "line": line_no}
        # The final public-parameter appendix fills gaps in the prose reference.
        # Earlier tables may describe local fields named 'model' or 'file'.
        if line_no > usage[:usage.find("### Session —")].count("\n") and line.startswith("| `"):
            cells = re.split(r"(?<!\\)\|", line)[1:-1]
            cells = [c.strip().replace("\\|", "|") for c in cells]
            if len(cells) == 4:
                name = cells[0].strip("`")
                if name in public:
                    tables[name] = dict(zip(["name", "type", "default", "description"], cells), line=line_no)
    rows = []
    for name in sorted(public, key=str.lower):
        definition = registries["definitions"].get(name, {})
        prose = bullets.get(name) or tables.get(name) or {}
        applicable = [label for label, h in helps.items() if name in h]
        if name in registries["definitions"] or name in registries["primary"]:
            applicable.insert(0, "Console")
        category, subgroup = categories.get(name, ("Evaluation and launchers", "Standalone options"))
        description = prose.get("description") or definition.get("description")
        if not description:
            description = next((h[name].get("desc") for h in helps.values() if name in h), None)
        if not description:
            raise ValueError("Missing description: " + name)
        default = prose.get("default")
        if default is None and "default" in definition:
            default = json.dumps(definition["default"], ensure_ascii=False)
        if default is None:
            m = re.search(r"defaults?\s*[:=]?\s+([^;.)]+)", description, re.I)
            default = re.sub(r'^to\s+', '', m[1]) if m else None
        if default is None and name in runtime_defaults:
            value = runtime_defaults[name][1]
            default = json.dumps(value, ensure_ascii=False) if value is not None else "Unset."
        if default is None:
            default = "Unset; see conditional behavior below."
        line = prose.get("line")
        source_file = "USAGE.md"
        if not line:
            source_file = session_path
            line = next((i for i, t in enumerate(session.splitlines(), 1) if re.match(r'\s*"?' + re.escape(name) + r'"?\s*:', t)), None)
            if line is None:
                source_file, line = job_help_lines[name]
        alias = re.search(r"[Aa]lias for\s+`?([\w-]+)", description)
        rows.append({"name": name, "category": category, "group": slug(category), "subgroup": subgroup,
                     "type": prose.get("type") or definition.get("type", "string"),
                     "default": default, "description": description, "applies_to": applicable,
                     "alias_for": alias[1] if alias else None,
                     "source": source_file, "line": line,
                     "runtime_default_line": runtime_defaults.get(name, (None, None, None))[2]})
    exclusions = json.loads((source / "tests/fixtures/parameterCoverage.json").read_text())["nonPublic"]
    known = core.split('MiniA._KNOWN_ARGUMENT_NAMES =', 1)[1].split('MiniA._IGNORED_INTERNAL_ARGUMENT_NAMES =', 1)[0]
    runtime = set(re.findall(r'\{ name: "([\w-]+)", type:', core))
    runtime.update(re.findall(r'args\.(\w+) = _\$', core))
    runtime.update(re.findall(r'"([a-z][\w-]*)"', known))
    missing = runtime - public - set(exclusions)
    if missing:
        raise ValueError('Runtime options missing public documentation: ' + ', '.join(sorted(missing)))
    commands = [{"syntax": json.loads('"' + a + '"'), "description": json.loads('"' + b + '"')} for a, b in re.findall(
        r'\{ command: "((?:[^"\\]|\\.)+)", description: "((?:[^"\\]|\\.)+)" \}', session)]
    modes = yaml.safe_load((source / "mini-a-modes.yaml").read_text())["modes"]
    utilities = []
    for path in sorted((source / "utils").glob("*.yaml")):
        doc = yaml.safe_load(path.read_text())
        if "help" in doc:
            utilities.append({"name": path.stem, "source": str(path.relative_to(source)),
                              "description": doc["help"].get("text", ""), "options": doc["help"].get("expects", [])})
    mcps = [str(p.relative_to(source)) for p in sorted((source / "mcps").glob("mcp-*.yaml"))]
    env = {}
    environment_paths = set(source.glob("mini-a*")) | set((source / "js").rglob("*.js"))
    for path in sorted(environment_paths):
        if path.suffix not in [".js", ".yaml"]:
            continue
        for i, line in enumerate(path.read_text().splitlines(), 1):
            for name in re.findall(r'getEnv\(["\x27]([A-Z][A-Z0-9_]+)["\x27]\)', line):
                env.setdefault(name, {"source": str(path.relative_to(source)), "line": i})
            for name in re.findall(r'["\x27](OAF_[A-Z0-9_]+)["\x27]', line):
                env.setdefault(name, {"source": str(path.relative_to(source)), "line": i})
    inputs = [session_path, core_path, "USAGE.md", "mini-a-modes.yaml",
              "tests/fixtures/parameterCoverage.json"] + HELP_FILES
    inputs += [str(p.relative_to(source)) for p in sorted((source / "utils").glob("*.yaml"))]
    inputs += [str(p.relative_to(source)) for p in sorted(source.glob('mini-a*.js')) if p.name not in inputs]
    inputs += [str(p.relative_to(source)) for p in sorted((source / "js").rglob("*.js")) if str(p.relative_to(source)) not in inputs]
    inputs += mcps
    features = json.loads((ROOT / '_data/features.json').read_text())
    inputs += sorted({entry['path'] for feature in features for entry in feature['sources']} - set(inputs))
    return {"runtime_source": core_path, "parameters": rows, "commands": commands, "modes": modes, "utilities": utilities,
            "mcps": mcps, "environment": env, "excluded": exclusions,
            "source_hashes": {p: hashlib.sha256((source / p).read_bytes()).hexdigest() for p in inputs}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = inventory(args.source)
    data["revision"] = args.revision
    overrides_file = ROOT / "_data/reference-overrides.json"
    overrides = json.loads(overrides_file.read_text()) if overrides_file.exists() else {}
    for row in data["parameters"]:
        row.update(overrides.get(row["name"], {}))
        def source_link(match):
            target = match[1]
            if re.match(r'^[a-z]+:', target) or target.startswith('/'):
                return match[0]
            if target.startswith('#'):
                target = row['source'] + target
            return '](https://github.com/OpenAF/mini-a/blob/' + args.revision + '/' + target + ')'
        row['description'] = re.sub(r'\]\(([^\s)]+)\)', source_link, row['description'])
    output = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    destination = ROOT / "_data/reference.json"
    if args.check:
        if destination.read_text() != output:
            raise SystemExit("Reference differs from the pinned source; refresh and review it.")
    else:
        destination.parent.mkdir(exist_ok=True)
        destination.write_text(output)
    print(f'{len(data["parameters"])} public options, {len(data["commands"])} commands, '
          f'{len(data["mcps"])} MCP servers, {len(data["utilities"])} utilities; source {args.revision[:12]}')


if __name__ == "__main__":
    main()
