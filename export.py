"""Baut die Seite (build.py) und kopiert alles Öffentliche nach dist/ für das Hosting."""
import shutil, subprocess, sys, pathlib
root = pathlib.Path(__file__).parent
subprocess.run([sys.executable, "build.py"], cwd=root, check=True)
dist = root / "dist"
shutil.rmtree(dist, ignore_errors=True); dist.mkdir()
for p in root.iterdir():
    if p.name in {"dist", "pages", "tests", ".git"} or p.suffix in {".py", ".md"} or p.name.startswith("."):
        continue
    (shutil.copytree if p.is_dir() else shutil.copy2)(p, dist / p.name)
(dist / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n")
(dist / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
print("dist/ fertig:", sum(1 for _ in dist.rglob('*') if _.is_file()), "Dateien")
