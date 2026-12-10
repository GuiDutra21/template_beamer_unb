"""Converte os links internos do PDF (destinos nomeados) em links diretos para a pagina.

Alguns visualizadores (por exemplo, a extensao de PDF do VS Code) nao seguem
destinos nomeados; links com pagina explicita funcionam em qualquer leitor.
Uso: python corrigir_links.py [apresentacao.pdf]
"""
import os
import sys
import pymupdf

arq = sys.argv[1] if len(sys.argv) > 1 else "apresentacao.pdf"
doc = pymupdf.open(arq)
n = 0
for pag in doc:
    for link in pag.get_links():
        if link["kind"] == pymupdf.LINK_NAMED and link.get("page", -1) >= 0:
            novo = {"kind": pymupdf.LINK_GOTO, "from": link["from"],
                    "page": link["page"], "to": pymupdf.Point(0, 0), "zoom": 0,
                    "xref": link["xref"]}
            pag.update_link(novo)
            n += 1
tmp = arq + ".tmp"
doc.save(tmp, garbage=1, deflate=True)  # regrava o arquivo inteiro (sem atualizacao incremental)
doc.close()
os.replace(tmp, arq)
print(f"{n} links convertidos em {arq}")
