#!/usr/bin/env python3
"""최종 60건 데이터 → deals.json (index.html 빌더 입력).

값 출처: 2026-12-10 00:40~02:35 KST 쿠팡 카테고리 화면 실측(할인율·가격·리뷰·도착일 그대로).
link 는 쿠팡 파트너스 '간편 링크 만들기'로 생성한 단축 URL(AF5302942).
"""
import json

# (cat, slug, name, badge, off, price, list, reviews, delivery, link)
ITEMS = [
    # ── 식품 (11) ──────────────────────────────────────────────
    ("food", "food-bread", "신라명과 쫄깃한 생우유 식빵, 390g", "쿠폰특가 · 베이커리", 49, 1800, 3530, 89860, "오늘 도착", "https://link.coupang.com/a/jlw3PuvFrU"),
    ("food", "food-yogurt", "서울우유 요거트 딸기, 85g×8개", "쿠폰특가 · 유제품", 43, 3890, 6900, 16690, "오늘 도착", "https://link.coupang.com/a/jlARyDN7Ke"),
    ("food", "food-curry", "오뚜기 3분 카레 약간매운맛, 200g×10개", "베스트 · 간편식", 50, 10900, 21800, 64006, "오늘 도착", "https://link.coupang.com/a/jlByCRfv2q"),
    ("food", "food-hanwoo-soup", "비비고 한우사골곰탕, 500g×6개", "베스트 · 국물요리", 59, 8410, 21000, 37525, "오늘 도착", "https://link.coupang.com/a/jlBAygLR2i"),
    ("food", "food-soup10", "비비고 사골곰탕, 500g×10개", "스테디셀러 · 간편식", 34, 11000, 16800, 204336, "오늘 도착", "https://link.coupang.com/a/jlBCEE1bTE"),
    ("food", "food-frank", "주부구단 목우촌 통그릴 프랑크, 290g×2", "쿠폰특가 · 간편식", 50, 4990, 9980, 46829, "오늘 도착", "https://link.coupang.com/a/jlBETlideS"),
    ("food", "food-milk-lowfat", "서울우유 목장의 신선함 저지방 우유, 1L", "쿠폰특가 · 유제품", 48, 1840, 3580, 35841, "오늘 도착", "https://link.coupang.com/a/jlBG3NIcPk"),
    ("food", "food-soyoil", "해표 콩기름 식용유, 1.5L×2", "베스트 · 조미료", 34, 9840, 15000, 440040, "오늘 도착", "https://link.coupang.com/a/jlBLe2D1AO"),
    ("food", "food-shrimp", "곰곰 냉동 흰다리 새우살, 300g", "베스트 · 냉동식품", 36, 6920, 10900, 145275, "오늘 도착", "https://link.coupang.com/a/jlBNa7JfX2"),
    ("food", "food-sikhye", "팔도 밥알없는 비락식혜, 175ml×30개", "베스트 · 음료", 36, 9500, 15000, 157548, "내일 새벽 도착", "https://link.coupang.com/a/jlBPuoTXA4"),
    ("food", "food-hershey", "허쉬 초콜릿드링크 오리지널, 190ml×24개", "베스트 · 음료", 37, 15640, 24900, 85720, "내일 도착", "https://link.coupang.com/a/jlBRCcT20y"),

    # ── 생활·주방 (21) ────────────────────────────────────────
    ("home", "comedo-kitchentowel", "코멧 천연펄프 키친타올 롤형 2겹 130매, 6롤", "베스트 · 주방용품", 45, 3990, 7300, 47488, "내일 도착", "https://link.coupang.com/a/jlxBNznJCK"),
    ("home", "kitchenart-egg", "키친아트 에그찜기, 아이보리, KA-7070", "핫딜 · 주방용품", 56, 8730, 19900, 13532, "내일 도착", "https://link.coupang.com/a/jlxEbQIp7k"),
    ("home", "comedo-pan28", "키친아트 뉴 티타늄 코팅 프라이팬, 28cm", "핫딜 · 주방용품", 50, 12800, 25980, 14241, "내일 도착", "https://link.coupang.com/a/jlxF690B7A"),
    ("home", "comedo-drain500", "코멧 싱크대 배수구 거름망, 500개", "베스트 · 주방용품", 61, 5990, 15700, 21444, "내일 도착", "https://link.coupang.com/a/jlxInVUJBk"),
    ("home", "kitchenart-kettle", "키친아트 솔리드 전기주전자, KAEK-B1500FT", "핫딜 · 주방가전", 61, 9900, 25900, 25162, "내일 도착", "https://link.coupang.com/a/jlxKqD08jY"),
    ("home", "homeplanet-scale", "홈플래닛 스테인레스 디지털 주방저울 1kg", "베스트 · 주방용품", 44, 6590, 11900, 44419, "오늘 도착", "https://link.coupang.com/a/jlxMy5AUcm"),
    ("home", "kitchenart-multipot", "키친아트 라팔 뉴 멀티포트 1.7L, KP-1007FT", "핫딜 · 주방가전", 57, 15100, 35900, 12418, "오늘 도착", "https://link.coupang.com/a/jlz21Dk2z6"),
    ("home", "comedo-chopsticks", "코멧 프리미엄 대나무 젓가락, 100개입", "베스트 · 주방용품", 64, 3570, 10000, 21347, "오늘 도착", "https://link.coupang.com/a/jlz5vbBt7s"),
    ("home", "locknlock-board", "락앤락 향균 마블 도마, 블랙", "핫딜 · 주방용품", 74, 7650, 29700, 6070, "오늘 도착", "https://link.coupang.com/a/jlz7TdQ8Z2"),
    ("home", "kitchen-eggbox", "달팽이리빙 자동 오픈 계란보관함 3단 30구", "핫딜 · 주방수납", 60, 7120, 18000, 11557, "오늘 도착", "https://link.coupang.com/a/jlz9VeROxg"),
    ("home", "tamsa-dishsoap", "탐사 베이킹소다 주방세제 레몬향, 780ml×2", "베스트 · 세제", 44, 5490, 9900, 152586, "내일 도착", "https://link.coupang.com/a/jlztzAcwXA"),
    ("home", "living-tamsa-refill", "탐사 주방세제 리필, 1.2L×2", "베스트 · 세제", 50, 4280, 8600, 93335, "오늘 도착", "https://link.coupang.com/a/jlAPspTNW8"),
    ("home", "2080-toothbrush", "2080 오리지날 미세모 칫솔, 10개입", "베스트 · 구강용품", 59, 4390, 10900, 59309, "오늘 도착", "https://link.coupang.com/a/jlzvK3sso0"),
    ("home", "liquid-tissue30", "리퀴드 천연펄프 3겹 휴지, 30롤, 30m", "베스트 · 생필품", 40, 10860, 18280, 15625, "내일 도착", "https://link.coupang.com/a/jlAbSqfWJU"),
    ("home", "comedo-hanger", "코멧 홈 미끄럼방지 회전형 옷걸이, 20개", "베스트 · 수납", 65, 6790, 19900, 25817, "오늘 도착", "https://link.coupang.com/a/jlAecf3IeO"),
    ("home", "glang-bathshoes", "글랑앤 미끄럼방지 욕실화, 그레이", "베스트 · 욕실용품", 40, 5900, 9900, 54757, "오늘 도착", "https://link.coupang.com/a/jlAgDYJi9Y"),
    ("home", "living-febreze", "퍼실 딥클린 초미세세탁 액체세제 리필, 1.8L", "베스트 · 세제", 57, 8980, 21200, 23368, "오늘 도착", "https://link.coupang.com/a/jlACIeTFh6"),
    ("home", "living-nitril", "코멧 니트릴장갑 화이트, 100개입", "베스트 · 생활용품", 65, 7290, 20900, 86335, "오늘 도착", "https://link.coupang.com/a/jlAE0h4ru0"),
    ("home", "living-mask", "가드데이 KF94 새부리형 마스크, 100매", "핫딜 · 위생용품", 69, 7500, 24900, 9597, "오늘 도착", "https://link.coupang.com/a/jlAG20ZlTg"),
    ("home", "living-sesemi", "코멧 2겹 컬러 아크릴 수세미, 5개", "베스트 · 주방용품", 40, 4750, 8000, 4733, "내일 도착", "https://link.coupang.com/a/jlAM2heolo"),
    ("home", "living-footwash", "온더바디 코튼풋 발을 씻자 풋샴푸, 510ml", "핫딜 · 바디케어", 53, 6450, 13800, 5302, "오늘 도착", "https://link.coupang.com/a/jlAK8jqyiG"),

    # ── 가전·IT (14) ─────────────────────────────────────────
    ("digital", "digital-earbuds-philips", "필립스 무선 ENC 블루투스 이어폰, TAT1109", "핫딜 · 음향기기", 80, 19800, 99000, 17028, "오늘 도착", "https://link.coupang.com/a/jlAVtiD7iS"),
    ("digital", "philips-lint", "필립스 보풀제거기, GC-026", "베스트 · 생활가전", 60, 9960, 25000, 43012, "오늘 도착", "https://link.coupang.com/a/jlAZ8VJXYi"),
    ("digital", "abko-keyboard", "앱코 멤브레인 유선 키보드, 108키", "핫딜 · PC주변기기", 78, 18900, 89000, 10890, "오늘 도착", "https://link.coupang.com/a/jlA4mrfnZk"),
    ("digital", "homeplanet-charger", "홈플래닛 25W 충전기 + C타입 케이블 세트", "베스트 · 모바일 액세서리", 65, 6990, 20000, 29094, "내일 도착", "https://link.coupang.com/a/jlA6Iy8KgC"),
    ("digital", "shinji-cable3", "신지모루 로프 C타입 고속충전 케이블 3개", "베스트 · 모바일 액세서리", 55, 8900, 19900, 88827, "오늘 도착", "https://link.coupang.com/a/jlA8Q6XG0q"),
    ("digital", "spidy-powerbank", "스피디 10000mAh 보조배터리", "핫딜 · 모바일 액세서리", 74, 8420, 33000, 21173, "내일 도착", "https://link.coupang.com/a/jlBbl3vLrM"),
    ("digital", "redmi-buds6", "샤오미 레드미 버즈 6 플레이", "핫딜 · 음향기기", 73, 12700, 48800, 8690, "내일 새벽 도착", "https://link.coupang.com/a/jlBdpKuc5Q"),
    ("digital", "ecopowertap-multitap", "에코파워탭 4구 멀티탭 2m", "베스트 · 전기용품", 44, 14200, 25500, 34355, "오늘 도착", "https://link.coupang.com/a/jlBW79aKVE"),
    ("digital", "homeplanet-qc3", "홈플래닛 QC3.0 18W 고속충전기 세트", "베스트 · 모바일 액세서리", 62, 5610, 14900, 42401, "내일 새벽 도착", "https://link.coupang.com/a/jlBZeuqljM"),
    ("digital", "pochen-heater", "포첸 2단 쿼츠 전기히터", "시즌특가 · 계절가전", 61, 11400, 29800, 4660, "내일 도착", "https://link.coupang.com/a/jlB1owR6LA"),
    ("digital", "digital-airpods-case", "신지모루 에어팟 케이스", "핫딜 · 모바일 액세서리", 77, 7930, 34900, 27426, "오늘 도착", "https://link.coupang.com/a/jlB5Iu0pxs"),
    ("digital", "digital-maxstill", "맥스틸 25W GaN 2포트 충전기", "핫딜 · 모바일 액세서리", 66, 3990, 12000, 4395, "오늘 도착", "https://link.coupang.com/a/jlCaAwupjw"),
    ("digital", "digital-selfiestick", "바나다 접이식 무선 셀카봉", "핫딜 · 모바일 액세서리", 71, 7570, 26330, 28291, "오늘 도착", "https://link.coupang.com/a/jlCej5rst2"),
    ("digital", "philips-shaver", "필립스 휴대용 전기면도기, PQ206", "베스트 · 이미용가전", 47, 18900, 36000, 9866, "오늘 도착", "https://link.coupang.com/a/jlB7SgnWoK"),

    # ── 뷰티 (14) ────────────────────────────────────────────
    ("beauty", "drg-snail", "닥터지 블랙 스네일크림, 50ml", "베스트 · 스킨케어", 70, 7910, 27000, 96866, "오늘 도착", "https://link.coupang.com/a/jlyoXBhqma"),
    ("beauty", "innisfree-cleansing", "이니스프리 화산송이 모공 BHA 클렌징 폼, 150g", "베스트 · 클렌징", 55, 5780, 13000, 82140, "오늘 도착", "https://link.coupang.com/a/jlyqTeQzYW"),
    ("beauty", "cellimax-pad", "셀리맥스 어성초 BHA 지우개 필링 패드, 60매", "베스트 · 스킨케어", 41, 9900, 17000, 66762, "오늘 도착", "https://link.coupang.com/a/jlysZPYHQW"),
    ("beauty", "ponds-remover", "폰즈 클리어 훼이스 립 앤 아이 리무버, 120ml", "베스트 · 클렌징", 51, 5280, 10900, 55428, "오늘 도착", "https://link.coupang.com/a/jlyuHZlR0e"),
    ("beauty", "medihill-mask", "메디힐 데일리 솔루션 마스크팩 3종, 30매", "베스트 · 마스크팩", 55, 20250, 45000, 52640, "오늘 도착", "https://link.coupang.com/a/jlywPyIf2i"),
    ("beauty", "ariul-pad", "아리얼 스트레스 릴리빙 립앤아이 리무버 패드 30p, 3개", "베스트 · 클렌징", 48, 6960, 13500, 39170, "오늘 도착", "https://link.coupang.com/a/jlyyYmATNQ"),
    ("beauty", "innisfree-powder", "이니스프리 노세범 미네랄 파우더, 5g×2", "베스트 · 메이크업", 46, 9640, 18000, 92612, "오늘 도착", "https://link.coupang.com/a/jlyAV2x7Ku"),
    ("beauty", "missha-mascara", "미샤 3D 마스카라, 7g, 블랙", "핫딜 · 메이크업", 56, 2880, 6600, 8057, "오늘 도착", "https://link.coupang.com/a/jlyJIAuBq0"),
    ("beauty", "aloe-cream", "김정문알로에 큐어 인텐시브 2X 크림, 50g", "핫딜 · 스킨케어", 75, 8240, 34000, 18592, "오늘 도착", "https://link.coupang.com/a/jlyL1slHTU"),
    ("beauty", "banilaco-lippencil", "바닐라코 스머징 립 펜슬, BE03 살몬 누드", "베스트 · 메이크업", 64, 4950, 14000, 11358, "오늘 도착", "https://link.coupang.com/a/jlyOguryxw"),
    ("beauty", "fmgt-brow", "fmgt 디자이닝 아이브로우 오토펜슬, 05 다크브라운", "베스트 · 메이크업", 43, 2830, 5000, 25098, "오늘 도착", "https://link.coupang.com/a/jlyQhe9dTw"),
    ("beauty", "lilybyred-liner", "릴리바이레드 나인투나인 서바이벌 펜라이너, 02 애쉬브라운", "베스트 · 메이크업", 40, 7110, 12000, 12907, "오늘 도착", "https://link.coupang.com/a/jlySKHXZng"),
    ("beauty", "missha-brow", "미샤 퍼펙트 아이브로우 스타일러, 라이트브라운", "베스트 · 메이크업", 46, 2700, 5000, 14563, "오늘 도착", "https://link.coupang.com/a/jlyWXj7C1I"),
    ("beauty", "beauty-missha-liner", "미샤 롱웨어 젤 펜슬 라이너, 피칸브라운", "베스트 · 메이크업", 46, 4260, 8000, 13413, "오늘 도착", "https://link.coupang.com/a/jlyUPRRdfg"),
]


def n(v):
    if v >= 10000:
        return f'{v / 10000:.1f}만'.replace('.0만', '만')
    return f'{v:,}'


def main():
    out = []
    for cat, slug, name, badge, off, price, lst, reviews, deliv, link in ITEMS:
        out.append({
            "cat": cat, "img": slug, "name": name, "badge": badge,
            "off": off, "price": price, "list": lst,
            "note": f'{deliv} · ' + ('' if cat == 'food' else '무료배송 · ') + f'리뷰 {n(reviews)}',
            "url": link,
            "copy_label": name.split(',')[0][:18] + ' 링크 복사',
        })
    json.dump(out, open('deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    miss = [i['name'] for i in out if not i['url']]
    print(f'{len(out)} items · links missing {len(miss)}')
    for m in miss:
        print('  -', m)


if __name__ == '__main__':
    main()
