import re
from pathlib import Path
import pymupdf4llm  # ou docling, se for PDF escaneado sem camada de texto

raw_dir = Path("raw_pdfs")
out_dir = raw_dir / "convertidos"
out_dir.mkdir(exist_ok=True)

for pdf_file in raw_dir.glob("*.pdf"):
    md_out = out_dir / f"{pdf_file.stem}.md"
    if md_out.exists():
        continue

    print(f"Extraindo {pdf_file.name}...")
    texto = pymupdf4llm.to_markdown(str(pdf_file))
    # Cola palavras quebradas por hífen no fim da linha
    texto = re.sub(r"([a-záéíóúâêôãõç])-\s*\n+\s*([a-záéíóúâêôãõç])", r"\1\2", texto)
    md_out.write_text(texto, encoding="utf-8")
    print(f"Salvo em: {md_out}")