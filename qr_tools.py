"""QR코드 수업 파일들이 함께 쓰는 작은 도우미입니다.

main4-1.py 와 main4-3.py 가 `from qr_tools import safe_filename` 으로 불러 씁니다.
같은 코드를 두 수업 파일에 복사하지 않고 여기 한 곳에 둔 까닭은,
수업 파일은 'QR코드 만들기'에만 집중하도록 짧게 두고
파일 이름 다듬기 같은 뒷정리는 이 파일만 고치면 되게 하려는 것입니다.
이 파일은 수업 파일(main4-*.py)과 같은 폴더에 있어야 합니다.
"""
import re
import sys

# qrcode 가 PNG 그림을 만들려면 Pillow 가 필요합니다. 없으면 알기 쉽게 안내하고 멈춥니다.
try:
    import PIL  # noqa: F401
except ImportError:
    print('Pillow 가 설치되어 있지 않아 QR코드 그림(PNG)을 만들 수 없습니다.')
    print('이 폴더에서 다음 명령으로 설치한 뒤 다시 실행하세요:')
    print('    pip install -r requirements.txt')
    sys.exit(1)

MAX_BYTES = 100  # 파일 이름 최대 길이(UTF-8 바이트). 한글은 한 글자에 3바이트입니다.

# 윈도우에서 파일 이름에 쓸 수 없는 글자 \ / : * ? " < > | 와 눈에 안 보이는 제어 문자
BAD_CHARS = re.compile(r'[\\/:*?"<>|\x00-\x1f\x7f]')
SCHEME = re.compile(r'^https?://', re.IGNORECASE)
# 윈도우가 장치 이름으로 예약해 둔 이름(CON.png 같은 파일은 만들 수 없습니다)
RESERVED = {'CON', 'PRN', 'AUX', 'NUL'}
RESERVED.update(f'COM{i}' for i in range(1, 10))
RESERVED.update(f'LPT{i}' for i in range(1, 10))


def safe_filename(text, number=1, used=None):
    """QR코드에 담을 글(text)로 저장할 파일 이름(.png 앞부분)을 만듭니다.

    QR코드에 담기는 내용은 그대로이고, 파일 이름만 다듬습니다.
    - 앞의 http:// 나 https:// 는 이름에서 뺍니다.
    - 파일 이름에 쓸 수 없는 글자는 _ 로 바꿉니다.
    - 너무 긴 이름은 MAX_BYTES 바이트까지만 씁니다(글자가 중간에 잘리지 않게).
    - 남는 것이 없으면 qr_<줄 번호> 를 씁니다.
    - used(set)를 주면, 이번 실행에서 이미 쓴 이름과 겹칠 때 _2, _3 을 붙입니다.
    """
    name = SCHEME.sub('', text.strip())
    name = BAD_CHARS.sub('_', name)
    name = name.encode('utf-8')[:MAX_BYTES].decode('utf-8', 'ignore')
    name = name.strip().rstrip('. ')  # 윈도우는 이름 끝의 점과 공백을 지워 버립니다.

    if name.split('.')[0].upper() in RESERVED:
        name = '_' + name
    if not name:
        name = f'qr_{number}'

    if used is not None:
        first, n = name, 2
        while name.lower() in used:  # 윈도우·맥은 대소문자가 달라도 같은 파일로 봅니다.
            name = f'{first}_{n}'
            n += 1
        used.add(name.lower())
    return name
