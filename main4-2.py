import sys
from pathlib import Path

import qrcode

# 이 파일이 있는 폴더를 기준으로 목록 파일을 찾습니다. 어느 폴더에서 실행해도 됩니다.
BASE = Path(__file__).resolve().parent
file_path = BASE / 'qr코드모음.txt'

if not file_path.exists():
    print('목록 파일을 찾을 수 없습니다:', file_path)
    print('qr코드모음.txt 를 이 파일과 같은 폴더에 두세요.')
    sys.exit(1)

try:
    # utf-8-sig: 메모장이 파일 맨 앞에 붙이는 보이지 않는 표시(BOM)까지 지우고 읽습니다.
    with open(file_path, 'rt', encoding='utf-8-sig') as f :
        read_lines = f.readlines()  #리스트의 형태로 넘겨줌
except UnicodeDecodeError:
    # 메모장에서 ANSI(CP949)로 저장한 파일이면 CP949로 다시 읽습니다.
    with open(file_path, 'rt', encoding='cp949') as f :
        read_lines = f.readlines()
    print('알림: UTF-8 파일이 아니어서 CP949(ANSI)로 읽었습니다.')

for number, line in enumerate(read_lines, start=1):
    line = line.strip()  #줄 마지막에 줄 바꿈 문자를 삭제합니다.
    if not line:
        print(f'{number}번째 줄은 빈 줄이라 건너뜁니다.')
        continue
    print(f'{number}. {line}')
