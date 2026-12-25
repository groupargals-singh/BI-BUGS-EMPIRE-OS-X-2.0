#!/usr/bin/env python3
"""Import pinned LGD ULB source-report archives and build a reviewable district crosswalk.

The ULB/coverage archives are source-derived snapshots mirrored by ramSeraph/opendata,
not a direct data.gov.in download. Current State/UT and district authority comes from
INDIA_LGD_STATES_DISTRICTS.json, refreshed directly from the official LGD public directory.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, shutil, subprocess, urllib.request, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build_lgd_ulb_reference import build

DATA=ROOT/'docs'/'MASTER_SPECIFICATION'/'data'
ARCHIVES=DATA/'source_archives'/'lgd_2026_12_08'
ARCHIVE_SOURCES={
 'urban_local_bodies.08Dec2026.csv.7z':('https://github.com/ramSeraph/opendata/releases/download/lgd-latest/urban_local_bodies.08Dec2026.csv.7z','bebd40692f879dbef91082cc1e92cd1fb0a31e9841f1642ea8d68a3d68a395e8','urban_local_bodies.08Dec2026.csv'),
 'statewise_ulbs_coverage.08Dec2026.csv.7z':('https://github.com/ramSeraph/opendata/releases/download/lgd-latest/statewise_ulbs_coverage.08Dec2026.csv.7z','fc92993ed2d338e14c691242d7db46b4b4e8aaeacde9de5a64fca0043c18f2f8','statewise_ulbs_coverage.08Dec2026.csv'),
}

def sha256(path:Path)->str:
 h=hashlib.sha256()
 with path.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()

def ensure_archives(refresh:bool=False)->None:
 ARCHIVES.mkdir(parents=True,exist_ok=True)
 for name,(url,expected,_) in ARCHIVE_SOURCES.items():
  path=ARCHIVES/name
  if refresh or not path.exists():
   request=urllib.request.Request(url,headers={'User-Agent':'BI-BUGS-EMPIRE-OS-X-2.0 reference-data importer/1.0'})
   with urllib.request.urlopen(request,timeout=90) as response, path.open('wb') as out: shutil.copyfileobj(response,out)
  actual=sha256(path)
  if actual!=expected: raise RuntimeError(f'SHA-256 mismatch for {name}: {actual}')
  print(f'Archive verified: {name} ({path.stat().st_size} bytes)')

def extract_latest()->None:
 for archive,(url,expected,member) in ARCHIVE_SOURCES.items():
  if not archive.startswith(('urban_local_bodies.','statewise_ulbs_coverage.')): continue
  target=ARCHIVES/member
  result=subprocess.run(['7zz','e','-y','-so',str(ARCHIVES/archive),member],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  if not result.stdout: raise RuntimeError(f'No extracted bytes from {archive}:{member}')
  name='LGD_URBAN_LOCAL_BODIES_08Dec2026.csv.gz' if member.startswith('urban_local_bodies.') else 'LGD_STATEWISE_ULBS_COVERAGE_08Dec2026.csv.gz'
  destination=DATA/name
  with destination.open('wb') as raw:
   with gzip.GzipFile(filename='',mode='wb',fileobj=raw,compresslevel=9,mtime=0) as gz: gz.write(result.stdout)
  print(f'Extracted and compressed: {destination.name} ({len(result.stdout)} source bytes)')

def main()->int:
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--refresh-archives',action='store_true',help='re-download pinned source archives and verify SHA-256')
 args=ap.parse_args()
 ensure_archives(args.refresh_archives)
 extract_latest()
 audit=build(DATA)
 print('LGD ULB reference import: PASS — source archives verified; unresolved rows retained for review')
 print(json.dumps(audit['counts'],indent=2))
 return 0
if __name__=='__main__': raise SystemExit(main())
