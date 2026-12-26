#!/usr/bin/env python3
"""yayin/surum.json: hosting'in hangi dosyaların değiştiğini anlaması için özet listesi."""
import hashlib, json
from pathlib import Path
Y=Path(__file__).parent/'yayin'
d={str(f.relative_to(Y)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(Y.rglob('*')) if f.is_file() and f.name!='surum.json'}
(Y/'surum.json').write_text(json.dumps({'dosyalar':d},indent=0)); print(len(d),'dosya listelendi.')
