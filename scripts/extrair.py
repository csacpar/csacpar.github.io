import pymupdf, sys, pathlib
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
for p in sorted(src.glob('*.pdf')):
    d=pymupdf.open(p); parts=[]; chars=0
    for i,pg in enumerate(d):
        t=pg.get_text("text"); chars+=len(t.strip())
        parts.append(f"\n===== PAGINA {i+1} =====\n{t}")
    (out/f"{p.stem}.txt").write_text("".join(parts),encoding='utf-8')
    print(p.stem, d.page_count, "paginas", chars, "chars", round(chars/max(d.page_count,1)))
