# QRCODE-Maker

파이썬 `qrcode` 라이브러리로 QR코드 그림(PNG)을 만드는 짧은 실습입니다.
세 파일을 순서대로 실행하면서 "QR코드 하나 만들기 → 파일에서 목록 읽기 → 목록으로 QR코드 여러 개 만들기"를 익힙니다.

## 단계별로 배우는 것

| 순서 | 파일 | 배우는 것 |
| --- | --- | --- |
| 1 | `main4-1.py` | 주소 하나(`www.naver.com`)로 QR코드를 만들어 PNG로 저장합니다. |
| 2 | `main4-2.py` | `qr코드모음.txt`를 한 줄씩 읽어 화면에 번호와 함께 보여 줍니다. |
| 3 | `main4-3.py` | 1과 2를 합쳐, 목록의 줄마다 QR코드 PNG를 하나씩 만듭니다. |

`qr_tools.py`는 1과 3이 함께 쓰는 도우미입니다. 주소를 파일 이름으로 바꿀 때
`/`, `?`, `:`처럼 파일 이름에 쓸 수 없는 글자를 `_`로 바꾸고, 너무 긴 이름은 줄입니다.
같은 코드를 두 파일에 복사하지 않고 한 곳에 두어, 수업 파일은 QR코드 만들기에만 집중하도록 했습니다.
수업 파일과 같은 폴더에 두어야 합니다.

## 설치

파이썬 3.9 이상을 권합니다. 저장소 폴더에서 아래 명령을 한 번 실행합니다.

**Windows (명령 프롬프트 또는 PowerShell)**

```
py -m pip install -r requirements.txt
```

**macOS / Linux (터미널)**

```
python3 -m pip install -r requirements.txt
```

`requirements.txt`에는 `qrcode[pil]` 한 줄이 들어 있습니다. `[pil]`을 붙여야 PNG를 만드는 Pillow도 함께 설치됩니다.

## 실행

**Windows**

```
py main4-1.py
py main4-2.py
py main4-3.py
```

**macOS / Linux**

```
python3 main4-1.py
python3 main4-2.py
python3 main4-3.py
```

다른 폴더에서 실행해도 됩니다(예: `py C:\work\QRCODE-Maker\main4-3.py`). 스크립트는 항상 자기 파일이 있는 폴더를 기준으로 목록을 읽고 결과를 저장합니다.

## 결과는 어디에 저장되나요

만든 PNG는 저장소 안의 **`결과`** 폴더에 모입니다. 폴더가 없으면 스크립트가 만듭니다.
저장할 때마다 화면에 `저장: 결과/www.naver.com.png`처럼 경로를 알려 주고,
같은 이름의 파일이 이미 있어 바꿔 쓴 경우에는 끝에 `(덮어씀)`을 붙입니다.
`main4-3.py`는 마지막에 만든 개수, 건너뛴 개수, 실패한 개수와 저장 폴더를 정리해 보여 줍니다.

`결과` 폴더는 `.gitignore`에 들어 있어 git에 올라가지 않습니다.

## 저장소에 들어 있는 PNG 다섯 개

`www.naver.com.png`, `www.google.com.png` 등 저장소 맨 위에 있는 PNG 다섯 개는 `qr코드모음.txt`로 미리 만들어 둔 **예시 결과물**입니다.
스크립트는 이 파일들을 건드리지 않고 `결과` 폴더에 새로 만듭니다.
설치된 `qrcode` 버전에 따라 새로 만든 그림의 무늬가 예시와 조금 다를 수 있지만, 휴대폰으로 읽으면 같은 주소가 나옵니다.

## 나만의 목록 만들기

1. `qr코드모음.txt`를 메모장 같은 편집기로 엽니다.
2. QR코드에 담을 주소나 글을 **한 줄에 하나씩** 적습니다. 빈 줄은 건너뜁니다.
3. 저장한 뒤 `main4-3.py`를 실행합니다.

파일 이름은 담은 내용으로 정해집니다. `https://example.com/a/b?x=1`은 `example.com_a_b_x=1.png`가 됩니다.
이름이 겹치면 `_2`, `_3`을 붙이고, 이름으로 쓸 글자가 남지 않으면 `qr_줄번호.png`를 씁니다.
QR코드 안에 담기는 내용은 바꾸지 않고 그대로 담습니다.

> **팁:** 주소 앞에 `https://`를 붙여 `https://www.naver.com`처럼 적으면, 휴대폰 카메라가 이를 링크로 알아보고 더 확실하게 열어 줍니다.
> `www.naver.com`만 적으면 기종에 따라 글자로만 보여 줄 수 있습니다. 파일 이름에서는 `https://`를 빼므로 이름은 그대로 `www.naver.com.png`입니다.

메모장에서 저장할 때 인코딩은 **UTF-8**을 권합니다. ANSI(CP949)로 저장해도 읽지만, 그때는 `알림: UTF-8 파일이 아니어서 CP949(ANSI)로 읽었습니다.`라고 알려 줍니다.

## 문제 해결

| 화면에 나온 말 | 까닭과 해결 |
| --- | --- |
| `ModuleNotFoundError: No module named 'qrcode'` | qrcode가 설치되지 않았습니다. 위의 **설치** 명령을 실행하세요. |
| `Pillow 가 설치되어 있지 않아 QR코드 그림(PNG)을 만들 수 없습니다.` | `pip install qrcode`처럼 `[pil]` 없이 설치한 경우입니다. `pip install -r requirements.txt`를 실행하세요. |
| `ModuleNotFoundError: No module named 'qr_tools'` | `qr_tools.py`가 수업 파일과 같은 폴더에 없습니다. 같은 폴더로 옮기세요. |
| `목록 파일을 찾을 수 없습니다: ...` | 표시된 경로에 `qr코드모음.txt`가 없습니다. 파일 이름과 위치를 확인하세요. |
| `UnicodeDecodeError: 'cp949' codec can't decode byte 0xff ...` | 목록 파일이 UTF-16("유니코드")으로 저장되었습니다. 메모장에서 **다른 이름으로 저장 → 인코딩: UTF-8**로 다시 저장하세요. |
| `실패: 3번째 줄은 글자가 너무 많아(3000자) QR코드 하나에 담을 수 없습니다.` | QR코드 하나에 담을 수 있는 양을 넘었습니다. 그 줄만 건너뛰고 나머지는 계속 만듭니다. 글을 줄이거나 여러 줄로 나누세요. |
| `실패: ... 파일로 저장하지 못했습니다.` | 폴더에 쓸 권한이 없거나 같은 이름의 폴더가 있습니다. 괄호 안의 까닭을 확인하세요. 나머지 줄은 계속 만듭니다. |
| `'python'은(는) 내부 또는 외부 명령, 실행할 수 있는 프로그램, 또는 배치 파일이 아닙니다.` | Windows에서는 `python` 대신 `py`를 써 보세요. 그래도 안 되면 파이썬을 설치할 때 "Add python.exe to PATH"를 체크하세요. |
| `error: externally-managed-environment` | 일부 macOS·Linux는 시스템 파이썬에 바로 설치하지 못하게 막습니다. `python3 -m venv .venv` → `source .venv/bin/activate` → `pip install -r requirements.txt` 순서로 가상환경을 만들어 설치하세요. |
