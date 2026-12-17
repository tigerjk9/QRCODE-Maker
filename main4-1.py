from pathlib import Path

import qrcode

from qr_tools import safe_filename

# 이 파일이 있는 폴더를 기준으로 삼습니다. 어느 폴더에서 실행해도 같은 곳에 저장됩니다.
BASE = Path(__file__).resolve().parent
# 만든 QR코드는 '결과' 폴더에 모읍니다. 저장소에 들어 있는 예시 PNG를 덮어쓰지 않기 위해서입니다.
out_dir = BASE / '결과'
out_dir.mkdir(exist_ok=True)

qr_data = 'www.naver.com'
qr_img = qrcode.make(qr_data)

save_path = out_dir / (safe_filename(qr_data) + '.png')
existed = save_path.exists()
qr_img.save(save_path)
print(f'저장: {save_path.relative_to(BASE)}' + (' (덮어씀)' if existed else ''))
