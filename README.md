# 셀러박스(SellerBox) — MVP 웹

1인 셀러·소상공인 재고·집기 직거래 장터 셀러박스의 배포용 정적 사이트입니다.

- 배포 주소(예정): https://semisonic1988-ux.github.io/sellerbox/
- 매물 접수 폼(네이버 폼): https://form.naver.com/response/AuUL3Q3tOf0

## 폴더 구성

```
work/sellerbox_pages/
├── src/                  원본 페이지 (여기를 고친다)
│   ├── index.html        메인 (patch.py가 시안에서 자동 생성)
│   ├── guide.html        이용안내
│   └── privacy.html      개인정보처리방침
├── patch.py              시안(work/b2b_stock_market) → src/index.html 변환 스크립트
├── build.py              src → 배포 루트 (img/, fonts/ 생성 + 페이지 복사)
├── verify_web.py         로컬 http 서버 + Playwright 검증 (qa/ 스크린샷)
├── make_og.py            og.png(1200×630) 생성
├── deploy.sh             빌드 → 커밋 → 푸시 → GitHub Pages 활성화
├── img/ fonts/           배포 자산 (빌드 산출물)
├── index.html guide.html privacy.html  배포 파일 (빌드 산출물, 커밋 대상)
├── og.png robots.txt sitemap.xml .nojekyll
└── qa/                   검증 스크린샷 (커밋 제외)
```

`src/index.html`, `img/`, `fonts/`, 루트 html은 빌드 산출물입니다. **페이지 내용을 고칠 때는
`src/`를 고치고 `python3 build.py`를 다시 돌리세요.** 접수 폼 주소를 바꾸려면
`patch.py`의 `FORM` 상수를 바꾸고 `patch.py` → `build.py` 순서로 다시 실행합니다.

## 다시 빌드

```bash
cd /workspace/work/sellerbox_pages
python3 patch.py     # 시안 -> src/index.html (문구·CTA·샘플 표시 정리)
python3 build.py     # 사진 크롭 + 폰트 서브셋 + 페이지 복사
```

## 검증

```bash
LD_LIBRARY_PATH=/workspace/.local/syslibs python3 verify_web.py
```

127.0.0.1 임의 포트로 사이트를 띄우고 1280 / 1024 / 390 세 해상도에서 콘솔 오류, 가로 넘침,
깨진 이미지, 샘플 배지 수, CTA 링크, 빈 상태, 상세 모달, 문서 페이지를 확인합니다.
스크린샷은 `qa/`에 저장됩니다.

## 배포

```bash
./deploy.sh
```

`semisonic1988-ux/sellerbox` 저장소가 먼저 있어야 합니다(Pickle의 GitHub 연동에는 저장소 생성
권한이 없어 사람이 한 번 만들어야 함). 저장소가 생기면 위 스크립트가 푸시하고 GitHub Pages를
`main` 브랜치 루트로 켭니다.

## 이번 단계에서 정한 것

- **샘플 매물**: 디자인 시안의 가상 매물 8건은 지우지 않고, 그리드 상단에 "아래 8건은 화면 예시(샘플)"
  배너를 두고 카드마다 `예시` 배지를 붙였습니다. 상세 모달에도 "예시 매물이라 거래 문의를 받지 않는다"는
  안내를 넣고, 문의 폼은 없앴습니다.
- **가짜 수치 제거**: "누적 거래 12,480건 / 평균 정리율 54% / 평균 성사 3.2일" 같은 지어낸 지표를
  "등록·게시 수수료 0원 / 접수 후 1~2일 연락 / 전국 택배·직거래"로 바꿨습니다.
- **CTA 통일**: 헤더·히어로·그리드 타일·하단 CTA·상세 모달 등 6곳 모두 네이버 폼으로 직행합니다.
  (3분 안내 모달은 없애고, 안내는 이용안내 페이지와 폼 상단 설명으로 옮겼습니다.)
- **카테고리 일치**: 접수 폼의 5개 카테고리(의류·잡화 / 생활용품 / 매장 집기·비품 / 포장재·부자재 / 기타)와
  사이트의 업종 필터·카드를 같은 이름으로 맞췄습니다.
- **수수료**: "거래 성사 수수료 2%(베타 면제)" → "0원(베타 기간)"으로 표기하고, 정식 오픈 시 사전 공지한다고
  이용안내에 적었습니다.
- **문의처**: 한푼줍줍과 동일하게 quicko888@gmail.com 을 운영 문의처로 공개했습니다.
- **사진**: 네이버 폼 제약에 맞춰 1~5장, 장당 10MB, JPG/PNG로 안내합니다.

## 자산

- 사진 8장: `work/b2b_stock_market/assets_raw/`의 시안용 생성 이미지(가상) → 900×675 크롭
- 폰트: Pretendard(OFL) 서브셋 4종, 각 약 41KB
