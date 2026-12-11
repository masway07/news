"""Ambil CSS asli dari <b:skin> template Blogger (XML) dan isi variabel $(...).
Pemakaian:  python tools/convert_css.py "Template Viomagz Nilai 100.xml"
Hasil menimpa assets/css/style.css. Cek hasilnya di browser; sesuaikan HTML bila perlu."""
import re, sys
xml = open(sys.argv[1], encoding='utf-8').read()
vars_ = dict(re.findall(r'<Variable name="([^"]+)"[^>]*? value="([^"]*)"', xml))
css = xml.split('Variable end */', 1)[1].split(']]></b:skin>', 1)[0]
css = re.sub(r'\$\(([^)]+)\)', lambda m: vars_.get(m.group(1), m.group(0)), css)
open('assets/css/style.css', 'w', encoding='utf-8').write(css)
print('assets/css/style.css ditulis')
