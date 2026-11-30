# 사용법: python build_stars.py hyg.csv   -> stars.json 생성
# hyg.csv: HYG 별 데이터베이스(CSV)를 내려받은 파일. 열 이름 ra(시), dec(도), mag가 있어야 해요.
import csv, json, sys
out = []
with open(sys.argv[1], newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        try:
            m = float(r['mag'])
            if m <= 6.5 and r.get('proper') != 'Sol':
                out.append([round(float(r['ra']), 3), round(float(r['dec']), 2), round(m, 1)])
        except (ValueError, KeyError):
            pass
json.dump(out, open('stars.json', 'w'), separators=(',', ':'))
print(len(out), '개 별 저장됨 -> stars.json')
