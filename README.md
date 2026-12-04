# 셀러박스 SellerBox

1인 셀러·소상공인의 남은 재고, 부자재, 매장 집기를 필요한 셀러에게 잇는 직거래 장터입니다.
지금은 매물을 모으는 베타 기간입니다.

- 사이트: https://sellerboxkr.xyz/
- 매물 접수(구글 폼): https://docs.google.com/forms/d/e/1FAIpQLSfyzaVm73F_eM_kl_p7qtaKXI3Ot9oCAUlPPCpazqvhqNIs-w/viewform
- 쇼룸 홍보 신청(구글 폼): https://docs.google.com/forms/d/e/1FAIpQLScHoQBVf8MzGRKm7-MwjzFGlEh8GFalL0vFHJ14NJFBan2IPg/viewform
- 이용안내: https://sellerboxkr.xyz/guide.html
- 개인정보처리방침: https://sellerboxkr.xyz/privacy.html
- 셀러 쇼룸(무료 홍보관): https://sellerboxkr.xyz/showroom/
- 문의: quicko888@gmail.com

## 구성

정적 사이트입니다. 빌드 도구 없이 그대로 호스팅됩니다.

- `index.html` — 매물 목록(현재는 화면 예시 8건)·이용 안내·접수 안내
- `guide.html` — 이용안내
- `privacy.html` — 개인정보처리방침
- `showroom/index.html` — 셀러 쇼룸(무료 홍보관). 무료 홍보 신청은 구글 폼으로 접수
- `img/` — 매물 예시 이미지, `fonts/` — Pretendard 서브셋

매물 등록·쇼룸 홍보 신청은 이 저장소가 아니라 구글 폼(Google Forms)으로 접수합니다. 응답은 연결된 Google 스프레드시트에 쌓이고, 30분마다 새 응답을 확인하는 예약 작업이 읽습니다.
