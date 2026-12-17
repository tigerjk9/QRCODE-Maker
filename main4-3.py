import sys
from pathlib import Path

import qrcode
from qrcode.exceptions import DataOverflowError

from qr_tools import safe_filename

# 이 파일이 있는 폴더를 기준으로 삼습니다. 어느 폴더에서 실행해도 같은 곳을 읽고 씁니다.
BASE = Path(__file__).resolve().parent
file_path = BASE / 'qr코드모음.txt'
# 만든 QR코드는 '결과' 폴더에 모읍니다. 저장소에 들어 있는 예시 PNG를 덮어쓰지 않기 위해서입니다.
out_dir = BASE / '결과'

if not file_path.exists():
    print('목록 파일을 찾을 수 없습니다:', file_path)
    print('qr코드모음.txt 를 이 파일과 같은 폴더에 두세요.')
    sys.exit(1)

try:
    # utf-8-sig: 메모장이 파일 맨 앞에 붙이는 보이지 않는 표시(BOM)까지 지우고 읽습니다.
    with open(file_path, 'rt', encoding='utf-8-sig') as f :
        read_lines = f.readlines()
except UnicodeDecodeError:
    # 메모장에서 ANSI(CP949)로 저장한 파일이면 CP949로 다시 읽습니다.
    with open(file_path, 'rt', encoding='cp949') as f :
        read_lines = f.readlines()
    print('알림: UTF-8 파일이 아니어서 CP949(ANSI)로 읽었습니다.')

out_dir.mkdir(exist_ok=True)
used_names = set()  # 이번 실행에서 쓴 파일 이름(겹치면 _2, _3 을 붙입니다)
made, overwritten, skipped, failed = 0, 0, 0, 0

for number, line in enumerate(read_lines, start=1):
    line = line.strip()
    if not line:
        print(f'{number}번째 줄은 빈 줄이라 건너뜁니다.')
        skipped += 1
        continue
    print(f'{number}. {line}')

    qr_data = line
    try:
        qr_img = qrcode.make(qr_data)
    except (DataOverflowError, ValueError):  # qrcode 7.x 는 이때 ValueError 를 냅니다.
        print(f'  실패: {number}번째 줄은 글자가 너무 많아({len(qr_data)}자) QR코드 하나에 담을 수 없습니다.')
        failed += 1
        continue

    save_path = out_dir / (safe_filename(qr_data, number, used_names) + '.png')
    existed = save_path.exists()
    try:
        qr_img.save(save_path)
    except OSError as e:
        print(f'  실패: {save_path.name} 파일로 저장하지 못했습니다. ({e.strerror or e})')
        failed += 1
        continue
    print(f'  저장: {save_path.relative_to(BASE)}' + (' (덮어씀)' if existed else ''))
    made += 1
    if existed:
        overwritten += 1

print()
note = f'(그중 덮어씀 {overwritten}개)' if overwritten else ''
print(f'끝: 만듦 {made}개{note}, 건너뜀 {skipped}개, 실패 {failed}개')
print('저장 폴더:', out_dir)
