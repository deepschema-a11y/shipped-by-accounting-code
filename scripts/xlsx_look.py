"""xlsx_look.py - what an .xlsx or .xlsm file contains beyond cells."""
import sys
import zipfile

def features(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
    return {"macros": any(n.endswith("vbaProject.bin") for n in names),
            "external_links": sum(n.startswith("xl/externalLinks/externalLink") for n in names),
            "connections": "xl/connections.xml" in names,
            "sheets": sum(n.startswith("xl/worksheets/sheet") for n in names)}

if __name__ == "__main__":
    print(features(sys.argv[1]))
