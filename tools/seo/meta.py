# -*- coding: utf-8 -*-
"""기존 페이지의 검색 정보 정리

  python3 tools/seo/meta.py

- 제목·설명(title, description, og) 을 검색어 기준으로 바꿉니다.
- 서비스·도구 페이지 끝에 '자주 묻는 질문'을 넣고, 화면에 보이는 질문으로 FAQPage 구조화 데이터를 만듭니다.
- 서비스(Service)·무료 도구(WebApplication)·키트 시공 순서(HowTo)·첫 화면 운영 주체 정보를 구조화 데이터로 넣습니다.
- 첫 화면·자료실·키트 페이지에 셀프시공 노트 링크를 넣습니다.
표시(<!--seo:...-->) 사이만 바꾸므로 여러 번 실행해도 결과가 같습니다.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from notes_data import NOTES  # noqa: E402

SITE = 'https://seuseurolab.com'
ORG = {'@id': SITE + '/#org'}
BR = ' | 스스로연구소'


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def esc(s):
    return html.escape(s, quote=True)


def strip(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


# ───────────────────────── 제목·설명
META = {
 'index': ('스스로연구소 | 상가·매장 셀프 인테리어와 원상복구, 직접 할 것과 맡길 것',
           '상가·매장 공사를 공정별로 나눠 직접 할 것과 맡길 것을 알려 드립니다. 7분 무료 공사비 절감 진단, 인테리어 견적서 검증, 원상복구 범위 진단, 셀프시공 자료실과 공정별 자재 키트까지.'),
 'sigongso': ('스스로시공소 · 반셀프 인테리어, 상가 공사를 공정별로 나누기' + BR,
              '상가·매장 공사에서 직접 할 공정, 맡길 공정, 꼭 확인할 공정을 나누고 자재·기술자·검수까지 연결합니다. 마감은 직접 해서 공사비를 줄이고, 전기·소방·설비는 검증된 기술자에게 맡깁니다.'),
 'wonsang': ('스스로원상복구 · 상가 원상복구 범위 진단과 퇴거 철거 비용 줄이기' + BR,
             '상가 퇴거·폐업 때 원상복구를 어디까지 해야 하는지 계약서와 입점 당시 상태, 판례로 판정하고 임대인 협의 자료와 직접 할 복구, 맡길 철거를 나눕니다. 무료 범위 간이진단.'),
 'changup': ('스스로창업 · 상가 계약 전 점포 진단, 창업 공사비 리스크 확인' + BR,
             '상가 계약 전에 전기 용량, 배기·급배수, 소방·용도, 간판 조건과 예상 공사비를 확인합니다. 카페·음식점·무인매장 창업 공사비의 절반은 계약 전에 정해집니다.'),
 'gonggan': ('스스로공간 · 공실 상가 임대 활성화, 임대인 Make-ready 진단' + BR,
             '공실 상가가 나가지 않는 이유를 공간 상태로 진단하고 최소·표준·적극 세 가지 예산별 개선안을 드립니다. 임대인과 중개사를 위한 공실 진단과 점포 리포트.'),
 'diagnosis': ('7분 공사비 절감 진단 · 셀프 인테리어 가능 공정 무료 판정' + BR,
               '업종·면적·현장 상태·예산·건물 조건을 넣으면 상가 공사를 공정별로 나누고 직접 할 수 있는지 판정합니다. 무료이고, 회원가입 없이 7분이면 됩니다.'),
 'estimate': ('인테리어 견적서 검증 · 누락·과다 항목 확인' + BR,
              '받은 인테리어 견적서의 누락·중복·과다 항목을 짚어 드립니다. 철거·폐기물, 보양, 전기 증설, 바닥 평탄화, 부가세처럼 자주 빠지는 항목과 따로 발주할 수 있는 공정까지 확인합니다.'),
 'guide': ('셀프 인테리어 가능 공정 판정 가이드 · 상업공간 27개 공정' + BR,
           '상업공간 27개 공정을 법률·안전·숙련·재시공·경제성 다섯 기준으로 판정했습니다. 도장·바닥·필름은 직접, 전기·가스·소방·구조는 등록 업체. 어떤 공정을 직접 해도 되는지 근거와 함께 봅니다.'),
 'pricing': ('상품·가격 · 무료 진단부터 실행 리포트, 현장 진단까지' + BR,
             '7분 무료 진단, 실행 리포트 Lite·Pro, 현장 진단, 반셀프 공정관리, 전문 공정 매칭까지. 상업공간 셀프시공에 필요한 만큼만 고르는 스스로연구소의 상품과 가격입니다.'),
 'about': ('연구소 소개 · 상업공간 셀프시공을 연구하는 곳' + BR,
           '스스로 할 수 있는 것과 없는 것을 연구합니다. 공간개발 경력 10년 이상, 340개 이상 공간을 기획·관리한 주식회사 블랭크가 운영하는 상업공간 셀프시공 연구소의 원칙과 공개 지표.'),
 'contact': ('문의·상담' + BR,
             '스스로시공소, 원상복구, 창업, 공간 서비스 문의와 파트너 등록. 상가·매장 공사를 어디까지 직접 할 수 있는지 이메일과 전화로도 상담할 수 있습니다.'),
 'resources': ('셀프시공 자료실 · 시공 항목·도구·자재·구매처·계산기' + BR,
               '상업공간 셀프시공 315개 항목, 공구 46가지, 자재 132가지, 구매처 92곳, 산출 계산기, 예산 템플릿, 공정 순서와 체크리스트, 셀프시공 노트를 한곳에 모았습니다.'),
 'catalog': ('셀프시공 총정리 315개 항목 · 시공 단계·도구·자재·참고 가격' + BR,
             '상가·매장 셀프 인테리어 315개 항목을 판정·난이도·시공 단계·필요한 도구와 자재·참고 가격·원상복구·주의 사항까지 정리했습니다. 검색해서 바로 찾을 수 있습니다.'),
 'tools': ('셀프 인테리어 공구 46가지 · 필수 공구부터 대여 공구까지' + BR,
           '셀프 인테리어에 쓰는 공구 46가지를 필수·권장·선택·안전·대여로 나눴습니다. 공구마다 고르는 기준과 추천 브랜드를 정리했습니다.'),
 'materials': ('셀프 인테리어 자재·부자재 132가지 · 규격·용도·참고 가격' + BR,
               '셀프 인테리어 자재·부자재 132가지를 카테고리별 규격, 용도, 참고 가격, 추천 브랜드로 정리했습니다. 품목마다 쿠팡 구매 링크를 연결했습니다.'),
 'stores': ('셀프 인테리어 자재 구매처 92곳 · 종합몰·전문몰·대여' + BR,
            '셀프 인테리어 자재와 공구를 어디서 사면 좋을지 구매처 92곳을 가격비교, 종합몰, 전문몰, 서비스, 대여, 설계 도구로 나눠 정리했습니다.'),
 'checklist': ('상가 인테리어 공정 순서 17단계 · 매장 오픈 체크리스트' + BR,
               '상가 인테리어 표준 공정 17단계와 단계별 셀프 가능 여부, 매장 오픈 전 15개 점검 항목, 직접 처리할 수 있는 행정·개통 절차, 업체 시공 검수 항목을 정리했습니다.'),
 'calc': ('인테리어 자재 계산기 · 페인트·데코타일·벽지·실리콘 수량' + BR,
          '페인트 통 수, 벽지 롤, 데코타일 박스, 타일, 걸레받이, LED 어댑터, 실리콘 수량과 계약전력·환풍기 용량을 바로 계산합니다. 45개 설계 기준값과 18개 산출 공식 포함.'),
 'budget': ('인테리어 예산표 템플릿 · 셀프·업체 비용 합산' + BR,
            '31개 영역의 자재·도구·업체·기타 비용을 적으면 예비비까지 자동으로 합산하는 인테리어 예산표입니다. 브라우저에 저장되고 표로 복사할 수 있습니다.'),
 'mall': ('스스로몰 · 셀프 인테리어 자재·공구와 공정별 키트' + BR,
          '셀프 인테리어 도구·자재 187개를 검색하고 공정별 키트 18종으로 한 번에 준비하세요. 페인트, 데코타일, 필름, 조명, CCTV까지 품목마다 쿠팡 대표 상품 사진과 구매 링크를 연결했습니다.'),
}
KIT_KW = {
 'paint': '셀프 페인트 준비물과 칠하는 순서', 'decotile': '데코타일 셀프 시공 준비물과 순서', 'film': '인테리어 필름 셀프 시공 준비물',
 'tambour': '템바보드 셀프 시공 준비물', 'rail': '레일조명 셀프 설치 준비물', 'led': 'LED 간접조명 셀프 설치 준비물',
 'window': '유리 시트지·창문 가림 셀프 시공', 'silicone': '실리콘 셀프 시공 준비물', 'acoustic': '매장 흡음재 셀프 시공 준비물',
 'security': '무인매장 CCTV·보안 장비 준비', 'cctv-wifi': '와이파이 CCTV 셀프 설치 준비물', 'cctv-poe': 'PoE CCTV 셀프 설치 준비물',
 'cctv-replace': '기존 CCTV 교체 준비물', 'display': '매장 진열대·타공판 셀프 설치', 'sign': '매장 실내 사인·연출 셀프 시공',
 'starter': '셀프 인테리어 입문 공구 세트', 'restore': '원상복구 셀프 준비물', 'open': '매장 오픈 전 점검 준비물',
}
KIT_NOTE = {'paint': 'paint', 'decotile': 'decotile', 'tambour': 'tambour', 'silicone': 'silicone', 'film': 'film', 'rail': 'lighting', 'led': 'lighting',
            'restore': 'restore-scope', 'security': 'unmanned-store', 'starter': 'self-vs-pro'}
NOTE_T = {n['slug']: n['title'] for n in NOTES}


# ───────────────────────── 화면에 보이는 자주 묻는 질문 (새로 넣는 페이지)
FAQ = {
 'index': [
  ('스스로연구소는 어떤 곳인가요?', '상가·매장 공사를 공정별로 나눠 직접 할 것, 맡길 것, 꼭 확인할 것을 알려 드리는 상업공간 셀프시공 연구소입니다. 무료 공사비 절감 진단, 견적서 검증, 원상복구 범위 진단, 계약 전 점포 진단과 셀프시공 자료실, 공정별 자재 키트를 운영합니다.'),
  ('셀프 인테리어로 상가 공사비를 얼마나 줄일 수 있나요?', '현장마다 다릅니다. 도장·바닥재·필름·집기처럼 직접 할 수 있는 마감 공정을 맡고, 전기·설비·소방처럼 맡겨야 하는 공정은 한 번에 모아 발주하는 방식으로 줄입니다. <a href="diagnosis">7분 진단</a>에 업종·면적·현장 상태를 넣으면 직접 할 수 있는 공정을 바로 볼 수 있습니다.'),
  ('직접 하면 안 되는 공정은 무엇인가요?', '전기 배선 신설과 콘센트 증설, 가스 배관, 소방시설 변경, 구조체 철거, 급배수 배관 신설은 자격 있는 등록 업체가 해야 합니다. 공정별 근거는 <a href="guide">공정 판정 가이드</a>와 <a href="note-self-vs-pro">셀프 인테리어 가능 범위</a> 글에 정리했습니다.'),
  ('진단은 정말 무료인가요?', '네. 7분 공사비 절감 진단과 원상복구 범위 간이진단은 무료이고 회원가입 없이 바로 쓸 수 있습니다. 사람이 검토하는 실행 리포트와 현장 진단은 <a href="pricing">유료 상품</a>입니다.'),
  ('직접 하기 어려운 공정은 기술자를 연결해 주나요?', '전기·소방·타일처럼 전문 공정만 따로 맡기고 싶다면 면허·보험·이력을 확인한 기술자를 연결합니다. 온라인 진단과 리포트는 전국에서, 현장 진단과 공정관리는 서울·경기 핵심 상권부터 진행합니다.'),
 ],
 'wonsang': [
  ('상가 원상복구는 어디까지 해야 하나요?', '원칙은 내가 임차했을 때의 상태로 돌려놓는 것입니다. 내가 설치하거나 바꾼 시설은 걷어내고, 계약서에 원상복구 특약이 있으면 특약이 먼저입니다. 판례는 계약 경위와 임대 당시 상태 등을 따져 범위를 개별적으로 정합니다. 자세한 내용은 <a href="note-restore-scope">상가 원상복구 범위</a> 글에 정리했습니다.'),
  ('전 임차인이 해 둔 인테리어도 철거해야 하나요?', '원칙적으로는 내가 받았을 때의 상태로 반환하면 됩니다. 다만 전 임차인 시설까지 복구한다는 특약이 있거나, 업종 전용 시설을 넘겨받아 같은 용도로 쓴 경우에는 철거 의무가 인정되기도 합니다. 인수 시설 목록과 입점 당시 사진이 중요한 이유입니다.'),
  ('원상복구를 하지 않고 나가면 보증금에서 얼마나 빠지나요?', '임대인이 대신 복구했다면 실제로 든 비용 범위에서 공제하는 것이 일반적입니다. 범위가 정해지지 않은 상태에서 받은 견적은 비교하기 어려우니, 범위부터 임대인과 글로 합의하세요.'),
  ('직접 할 수 있는 복구는 무엇인가요?', '도장 원복, 시트·필름 제거, 비접착 바닥재 걷기, 선반 철거와 앵커 구멍 메우기, 집기 반출은 직접 할 수 있습니다. 전기·가스·덕트·급배수와 구조물 철거는 업체에 맡깁니다. 필요한 도구는 <a href="kit-restore">원상복구 셀프 키트</a>에 모았습니다.'),
  ('간이진단 결과로 임대인과 협의해도 되나요?', '간이진단은 계약서 조항 유형과 설치 시설로 만든 초안이라 법률 자문이 아니고, 계약서 전문을 봐야 확정됩니다. 협의 자료가 필요하면 서면 초안과 철거 대상 목록이 들어간 협의 패키지를, 분쟁이 진행 중이면 변호사 상담을 권합니다.'),
 ],
 'changup': [
  ('상가 계약 전에 무엇을 확인해야 하나요?', '전기 계약용량, 배기 덕트 경로, 급배수, 건축물대장 용도, 다중이용업소 해당 여부, 실외기·간판 위치, 공사 시간 규정, 원상복구 특약입니다. 항목별로 왜 중요한지는 <a href="note-store-contract-check">상가 계약 전에 꼭 확인할 9가지</a>에 정리했습니다.'),
  ('계약 전 리스크 리포트는 무엇을 보고 만드나요?', '매물 주소, 업종, 희망 면적과 현장 사진으로 전기 용량, 배기·급배수, 소방·용도, 옥외광고 조건, 예상 공사비 범위, 치명 리스크 유무를 정리합니다. 중개사 상담 자료로 함께 쓸 수 있습니다.'),
  ('계약한 뒤에는 어떻게 이어지나요?', '리포트의 점포 조건과 예산 시뮬레이션이 스스로시공소 진단의 초기값이 됩니다. 같은 내용을 다시 입력하지 않고 공정표, 구매 목록, 비용 3안으로 넘어갑니다.'),
  ('점포환경개선 지원사업도 셀프 시공이 되나요?', '공고마다 다릅니다. 지역·업종·창업 시기에 맞는 지원사업 후보를 찾고, 각 사업이 셀프 시공을 인정하는지 공고별로 확인해 드립니다.'),
 ],
 'gonggan': [
  ('공실 상가는 얼마를 들여 고쳐야 하나요?', '최소·표준·적극 세 가지 예산으로 개선 범위와 예상 효과를 나눠 봅니다. 아무것도 하지 않는 것과 과하게 투자하는 것 사이에서 공실 기간을 줄일 수 있는 범위를 찾는 것이 목적입니다.'),
  ('공실 진단에서는 무엇을 보나요?', '설비 상태, 첫인상 요소, 업종 적합성, 전 임차인의 원상복구 미비 항목을 봅니다. 임차인이 왜 계약하지 않는지를 공간 상태로 설명합니다.'),
  ('임대인이 직접 할 수 있는 개선은 무엇인가요?', '도장, 청소, 조명 교체처럼 직접 할 수 있는 항목과 업체에 맡길 항목을 나눕니다. 직접 할 항목의 자재는 <a href="kit-paint">셀프 도장 키트</a>와 <a href="kit-open">오픈 직전 점검 키트</a>로 준비할 수 있습니다.'),
  ('중개사도 이용할 수 있나요?', '네. 계약 전에 전기·배기·소방·공사비 리스크를 요약한 점포 리포트를 건당 또는 중개사 패키지로 제공합니다. 임차인 상담에 붙여 쓸 수 있습니다.'),
 ],
 'estimate': [
  ('인테리어 견적서에서 자주 빠지는 항목은 무엇인가요?', '철거·폐기물 반출, 보양, 운반·양중비, 전기 증설과 분전반, 덕트 배출부 마감, 바닥 평탄화, 퍼티·프라이머, 소방 완비증명, 간판 허가 대행, 부가세입니다. 읽는 법은 <a href="note-estimate-check">인테리어 견적서 보는 법</a>에 정리했습니다.'),
  ('셀프 시공 계획이 없어도 검증을 받을 수 있나요?', '네. 셀프 여부와 관계없이 받은 견적서를 검토합니다. 업체 공사로 진행하더라도 빠진 항목과 겹친 항목을 미리 알면 계약 조건을 정하기 쉬워집니다.'),
  ('검증은 어떻게 진행되나요?', '신청하면 견적서 파일을 보낼 이메일 주소를 안내해 드립니다. 보내 주신 견적서의 공정명을 표준화하고 항목을 검토해 누락·과다 항목과 따로 발주할 수 있는 항목을 정리합니다. 초기에는 담당자가 직접 검토합니다.'),
  ('비용은 얼마인가요?', '견적서 검증은 <a href="pricing">실행 리포트 Pro</a>에 포함되어 있고 단독으로도 신청할 수 있습니다. 금액은 신청 후 안내 메일로 먼저 알려 드리고, 동의하신 뒤에 진행합니다.'),
  ('공사 금액이 크면 업체 등록을 확인해야 하나요?', '공사 예정금액이 1,500만원 이상인 실내건축 공사는 실내건축공사업 등록 업체가 맡아야 합니다. 건설산업지식정보시스템(KISCON)에서 등록 여부를 확인하고 계약서에 등록번호를 적어 두세요.'),
 ],
 'diagnosis': [
  ('진단에는 무엇을 입력하나요?', '업종, 면적과 층고, 현장 상태, 공사 범위, 예산과 기간, 건물 조건(임대인 동의, 다중이용업소, 용도변경, 관리사무소 승인), 직접 해 본 경험을 고릅니다. 회원가입은 필요 없습니다.'),
  ('판정은 어떤 기준으로 나오나요?', '공정마다 법률(자격이 필요한가), 안전, 숙련, 재시공, 경제성 다섯 기준으로 봅니다. 법률이나 안전에 걸리는 공정은 다른 점수가 좋아도 업체 공정으로 판정합니다. 공정별 근거는 <a href="guide">공정 판정 가이드</a>에 공개했습니다.'),
  ('결과는 얼마나 정확한가요?', '무료 진단은 업종·상태·경험을 반영한 규칙 기반 초안입니다. 현장 사진과 도면 없이 낸 결과이므로, 유료 리포트에서 사람이 다시 검토하고 현장 진단에서 실측으로 보정합니다.'),
  ('진단 다음에는 무엇을 하면 되나요?', '직접 할 공정은 <a href="mall">스스로몰</a>의 공정별 키트로 준비하고, 맡길 공정은 견적을 받아 <a href="estimate">견적서 검증</a>으로 확인하세요. 공정 순서와 예산 3안이 필요하면 실행 리포트를 신청하면 됩니다.'),
 ],
 'guide': [
  ('셀프 인테리어로 직접 해도 되는 공정은 무엇인가요?', '도장, 인테리어 필름, 도배, 데코타일, 장판, 비내력 경량 철거, 수전 교체, 가구·집기 배치, 사인·연출은 직접 할 수 있는 공정입니다. 덕트·냉난방·에폭시 바닥·타일·창호는 전문가 동행을 권합니다.'),
  ('전기 공사는 어디까지 직접 할 수 있나요?', '전구·소켓·꽂음접속기 교체처럼 시행령이 정한 경미한 공사까지입니다. 배선 신설, 콘센트·스위치 증설, 분전반 작업은 전기공사업 등록 업체만 할 수 있습니다(전기공사업법 제3조).'),
  ('판정은 어떻게 정하나요?', '법률·안전·숙련·재시공·경제성을 공정마다 점수로 매깁니다. 법률이나 안전에서 걸리면 나머지가 좋아도 맡기는 공정으로 판정합니다. 기준과 사례는 <a href="note-self-vs-pro">셀프 인테리어, 어디까지 직접 해도 될까</a>에서 풀어 썼습니다.'),
  ('내 현장에는 어떻게 적용하나요?', '같은 공정도 업종, 현장 상태, 경험에 따라 판정이 달라집니다. <a href="diagnosis">7분 진단</a>에 현장 조건을 넣으면 이 가이드의 기준으로 공정별 판정을 받을 수 있습니다.'),
 ],
 'checklist': [
  ('상가 인테리어는 어떤 순서로 하나요?', '먼지 나는 공정, 벽 속에 숨는 설비·전기, 목공, 마감(필름·도장·바닥·도배), 설치(조명·집기·사인), 청소 순서입니다. 순서를 바꾸면 생기는 문제는 <a href="note-interior-order">상가 인테리어 공정 순서 17단계</a>에 정리했습니다.'),
  ('필름과 도배는 무엇을 먼저 하나요?', '필름을 먼저 붙입니다. 필름은 먼지 나는 공정이 끝난 뒤, 도배 전에 붙여야 들뜨지 않고 경계가 깔끔합니다.'),
  ('업체 시공 검수는 언제 하나요?', '잔금을 치르기 전에 합니다. 이 페이지의 검수 항목을 공정이 끝날 때마다 확인하고 사진을 남기면 하자가 생겼을 때 근거가 됩니다.'),
 ],
 'calc': [
  ('페인트는 몇 통 사야 하나요?', '면적 × 도장 횟수 ÷ (이론도포량 ㎡/L × 0.75)로 구합니다. 46㎡를 2회, 이론도포량 6㎡/L로 칠하면 약 20.4L입니다. 계산기에 면적만 넣으면 통 수까지 나옵니다.'),
  ('데코타일은 몇 박스가 필요한가요?', '바닥 면적(㎡) ÷ 3.24 × 1.1입니다. 3.24㎡는 600mm 각 타일 9장이 든 한 박스의 면적이고, 1.1은 재단 손실과 여분입니다.'),
  ('필요한 전기 용량은 어떻게 계산하나요?', '쓸 기기의 정격 전력을 모두 더하고 동시 사용률 0.7~0.8을 곱해 계약전력(kW)과 비교합니다. 넘으면 한전 증설 신청과 전기공사업체 공사가 필요합니다.'),
  ('LED 간접조명 어댑터는 몇 W짜리를 사야 하나요?', '스트립 W/m × 길이(m) × 1.2 이상으로 고릅니다. 10W/m 스트립 8m라면 96W이니 120W(24V 5A) 어댑터가 맞습니다.'),
 ],
}

# ───────────────────────── Service / WebApplication
def offer(name, lo=None, hi=None, free=False):
    o = {'@type': 'Offer', 'name': name, 'priceCurrency': 'KRW'}
    if free:
        o['price'] = 0
    else:
        o['priceSpecification'] = {'@type': 'PriceSpecification', 'minPrice': lo, 'maxPrice': hi, 'priceCurrency': 'KRW'}
    return o


KR = {'@type': 'Country', 'name': '대한민국'}
SERVICE = {
 'sigongso': dict(name='스스로시공소', serviceType='반셀프 인테리어 공정 설계·기술자 연결', audience='상가·매장 임차인과 예비 창업자',
                  offers=[offer('7분 공사비 절감 진단', free=True), offer('실행 리포트 Lite', 29000, 49000), offer('실행 리포트 Pro', 99000, 149000),
                          offer('현장 진단', 290000, 490000), offer('반셀프 공정관리', 690000, 1500000)]),
 'wonsang': dict(name='스스로원상복구', serviceType='상가 원상복구 범위 판정·퇴거 철거 관리', audience='퇴거·폐업·이전을 앞둔 임차인',
                 offers=[offer('원상복구 범위 간이진단', free=True)]),
 'changup': dict(name='스스로창업', serviceType='상가 계약 전 점포 리스크 진단', audience='상가 계약을 앞둔 예비 창업자', offers=[]),
 'gonggan': dict(name='스스로공간', serviceType='공실 상가 진단·임대 준비(Make-ready)', audience='임대인·중개사·가맹본부', offers=[]),
 'estimate': dict(name='인테리어 견적서 검증', serviceType='인테리어 견적서 검토', audience='인테리어 견적을 받은 상가·매장 운영자', offers=[]),
}
APP = {
 'diagnosis': ('7분 공사비 절감 진단', '업종·면적·현장 상태·예산·건물 조건으로 상가 공사를 공정별로 나누고 직접 할 수 있는지 판정하는 무료 도구'),
 'calc': ('인테리어 자재 산출 계산기', '페인트·벽지·데코타일·타일·걸레받이·LED 어댑터·실리콘 수량과 계약전력·환풍기 용량을 계산하는 무료 도구'),
 'budget': ('인테리어 예산 템플릿', '31개 영역의 자재·도구·업체 비용과 예비비를 합산하는 무료 예산표'),
}


def service_node(p, url, desc):
    d = SERVICE[p]
    n = {'@type': 'Service', '@id': url + '#service', 'name': d['name'], 'serviceType': d['serviceType'], 'description': desc,
         'provider': ORG, 'areaServed': KR, 'availableLanguage': 'ko', 'url': url,
         'audience': {'@type': 'BusinessAudience', 'audienceType': d['audience']}}
    if d['offers']:
        n['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': d['name'] + ' 상품', 'itemListElement': d['offers']}
    return n


def app_node(p, url):
    name, d = APP[p]
    return {'@type': 'WebApplication', '@id': url + '#app', 'name': name, 'description': d, 'url': url, 'applicationCategory': 'BusinessApplication',
            'operatingSystem': '웹 브라우저', 'inLanguage': 'ko-KR', 'isAccessibleForFree': True, 'provider': ORG,
            'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'KRW'}}


# ───────────────────────── 첫 화면 운영 주체
def home_nodes():
    org = {'@type': 'Organization', '@id': SITE + '/#org', 'name': '스스로연구소', 'alternateName': ['SEUSEURO LAB', '스스로 연구소'], 'url': SITE + '/',
           'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/img/logo-512.png', 'width': 512, 'height': 512},
           'image': SITE + '/assets/img/og-image.jpg',
           'description': '상가·매장 같은 상업공간 공사를 공정별로 나눠 직접 할 공정, 맡길 공정, 꼭 확인할 공정을 알려 주는 상업공간 셀프시공 연구소입니다.',
           'email': 'spaceblank0100@gmail.com', 'telephone': '+82-10-2384-9580', 'areaServed': KR,
           'knowsAbout': ['상업공간 셀프 인테리어', '반셀프 인테리어', '상가 원상복구', '인테리어 견적서 검증', '상가 계약 전 점포 진단',
                          '공실 상가 임대 준비', '셀프 시공 자재와 공구', '매장 CCTV 셀프 설치'],
           'founder': {'@id': SITE + '/#founder'},
           'parentOrganization': {'@type': 'Organization', 'name': '주식회사 블랭크', 'alternateName': '㈜블랭크'},
           'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': 'spaceblank0100@gmail.com',
                            'telephone': '+82-10-2384-9580', 'areaServed': 'KR', 'availableLanguage': 'Korean'}}
    person = {'@type': 'Person', '@id': SITE + '/#founder', 'name': '최시준', 'jobTitle': '대표',
              'worksFor': {'@type': 'Organization', 'name': '주식회사 블랭크'},
              'description': '공간개발 경력 10년 이상, 340개 이상 공간 기획·관리', 'knowsAbout': ['상업공간 개발', '공간 기획', '상가 임대']}
    site = {'@type': 'WebSite', '@id': SITE + '/#site', 'name': '스스로연구소', 'alternateName': 'SEUSEURO LAB', 'url': SITE + '/', 'inLanguage': 'ko-KR',
            'publisher': ORG,
            'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE + '/catalog?q={search_term_string}'},
                                'query-input': 'required name=search_term_string'}}
    return [org, person, site]


# ───────────────────────── 키트 HowTo
TOOL_ROLES = {'공구', '안전'}


def kit_howto(s, url, name):
    m = re.search(r'<ol class="steps-line">(.*?)</ol>', s, re.S)
    if not m:
        return None
    steps = [strip(x) for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]
    items = re.findall(r'<div class="ki-role">([^<]*)</div>.*?<h3>(.*?)</h3>', s, re.S)
    starter = url.endswith('kit-starter')
    tools = [strip(h) for r, h in items if starter or r in TOOL_ROLES]
    supplies = [strip(h) for r, h in items if not (starter or r in TOOL_ROLES)]
    n = {'@type': 'HowTo', '@id': url + '#howto', 'name': name + ' 시공 순서', 'inLanguage': 'ko-KR',
         'step': [{'@type': 'HowToStep', 'position': i, 'name': t, 'text': t} for i, t in enumerate(steps, 1)]}
    if supplies:
        n['supply'] = [{'@type': 'HowToSupply', 'name': x} for x in supplies]
    if tools:
        n['tool'] = [{'@type': 'HowToTool', 'name': x} for x in tools]
    return n


# ───────────────────────── 화면 조각
def faq_html(items):
    det = ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in items)
    return ('<!--seo:faq-->\n<section class="section" id="faq"><div class="wrap">\n  <div class="sec-head"><h2>자주 묻는 질문</h2></div>\n'
            f'  <div class="faq">{det}</div>\n</div></section>\n<!--/seo:faq-->\n\n')


def home_notes_html():
    pick = [('restore-scope', '내가 설치한 것, 원래 있던 것, 물려받은 것. 판례와 보증금 공제까지'),
            ('store-contract-check', '전기 용량, 배기, 소방, 건축물 용도, 간판, 원상복구 특약'),
            ('interior-order', '철거부터 청소까지, 순서를 바꾸면 다시 하게 되는 이유'),
            ('estimate-check', '빠지기 쉬운 10가지 항목과 업체를 비교하는 기준'),
            ('self-vs-pro', '직접 해도 되는 공정과 법·안전 때문에 맡겨야 하는 공정'),
            ('decotile', '박스 수 계산, 중심선 잡기, 이음새가 벌어지는 이유')]
    li = ''.join(f'<li><a href="note-{k}"><strong>{esc(NOTE_T[k])}</strong><span>{esc(t)}</span></a></li>' for k, t in pick)
    return ('<!--seo:notes-->\n<section class="section home-notes" id="notes"><div class="wrap">\n'
            '  <div class="sec-head"><h2>셀프시공 노트</h2><p>공사를 앞두고 많이 묻는 질문에 답을 먼저 쓰고, 근거와 순서를 붙였습니다.</p></div>\n'
            f'  <ul>{li}</ul>\n  <p class="more"><a class="btn btn-outline" href="notes">노트 {len(NOTES)}편 모두 보기</a></p>\n</div></section>\n<!--/seo:notes-->\n\n')


def put_block(s, name, block, before_patterns):
    a, b = f'<!--seo:{name}-->', f'<!--/seo:{name}-->'
    if a in s:
        i, j = s.index(a), s.index(b) + len(b)
        while j < len(s) and s[j] == '\n':
            j += 1
        return s[:i] + block + s[j:]
    for pat in before_patterns:
        k = s.rfind(pat)
        if k != -1:
            return s[:k] + block + s[k:]
    raise SystemExit(f'위치를 찾지 못함: {name}')


def set_meta(s, title, desc):
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{esc(title)}</title>', s, count=1, flags=re.S)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*'):
        s = re.sub(pat, lambda m: m.group(1) + esc(desc), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(title), s, count=1)
    return s


def visible_faq(s):
    return [(strip(q), strip(a)) for q, a in re.findall(r'<details><summary>(.*?)</summary><div class="a">(.*?)</div></details>', s, re.S)]


MANAGED = {'FAQPage', 'Service', 'WebApplication', 'HowTo', 'Person'}


def set_ld(s, p, desc):
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    data = json.loads(m.group(1))
    graph = data['@graph']
    url = SITE + '/' if p == 'index' else f'{SITE}/{p}'
    graph = [g for g in graph if g.get('@type') not in MANAGED]
    if p == 'index':
        graph = [g for g in graph if g.get('@type') not in ('Organization', 'WebSite')] + home_nodes()
    for g in graph:
        if g.get('@type') == 'WebPage':
            g['description'] = desc
    if p in SERVICE:
        graph.append(service_node(p, url, desc))
    if p in APP:
        graph.append(app_node(p, url))
    if p.startswith('kit-'):
        h1 = strip(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1))
        h = kit_howto(s, url, h1)
        if h:
            graph.append(h)
    if p == 'index' and not any(g.get('@type') == 'WebPage' for g in graph):
        graph.insert(0, {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': '스스로연구소', 'description': desc, 'inLanguage': 'ko-KR',
                         'isPartOf': {'@id': SITE + '/#site'}, 'about': ORG})
    qa = visible_faq(s)
    if qa:
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]})
    data['@graph'] = graph
    new = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
    return s[:m.start()] + new + s[m.end():]


def main():
    pages = [f[:-5] for f in sorted(os.listdir(ROOT)) if f.endswith('.html') and not f.startswith('note') and f not in ('admin.html', '404.html')]
    for p in pages:
        f = p + '.html'
        s = rd(f)
        title = desc = None
        if p in META:
            title, desc = META[p]
        elif p.startswith('kit-'):
            k = p[4:]
            h1 = strip(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1))
            title = f'{h1} · {KIT_KW[k]}{BR}'
            desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        if title:
            s = set_meta(s, title, desc)
        else:
            desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
        if p in FAQ:
            s = put_block(s, 'faq', faq_html(FAQ[p]), ['<section class="cta-band"', '</main>'])
        if p == 'index':
            s = put_block(s, 'notes', home_notes_html(), ['<section class="section-tight section-mist">'])
        if p == 'resources':
            card = ('<!--seo:notes--><a class="lib-card" href="notes"><div class="n">' + str(len(NOTES)) + '<small>편</small></div><h3>셀프시공 노트</h3>'
                    '<p>원상복구 범위, 계약 전 확인, 공정 순서, 견적서 보는 법, 셀프 시공 방법을 질문별로 정리</p></a><!--/seo:notes-->')
            s = put_block(s, 'notes', card, ['<a class="lib-card" href="catalog">'])
        if p.startswith('kit-'):
            k = p[4:]
            if k in KIT_NOTE:
                slug = KIT_NOTE[k]
                line = f'<p class="mt-16"><!--seo:note-->순서마다 자세한 방법과 자주 하는 실수는 셀프시공 노트의 <a href="note-{slug}" style="color:var(--navy);text-decoration:underline;text-underline-offset:3px">{esc(NOTE_T[slug])}</a>에 정리했습니다.<!--/seo:note--></p>'
            elif not k.startswith('cctv'):
                line = '<p class="mt-16"><!--seo:note-->이 공정이 전체 공사에서 몇 번째인지는 <a href="note-interior-order" style="color:var(--navy);text-decoration:underline;text-underline-offset:3px">상가 인테리어 공정 순서 17단계</a>에서 확인하세요.<!--/seo:note--></p>'
            else:
                line = ''
            s = re.sub(r'<p class="mt-16"><!--seo:note-->.*?<!--/seo:note--></p>', '', s, flags=re.S)
            if line:
                s = re.sub(r'(<ol class="steps-line">.*?</ol>)', lambda m: m.group(1) + line, s, count=1, flags=re.S)
        s = set_ld(s, p, desc)
        wr(f, s)
    print('pages', len(pages))


if __name__ == '__main__':
    main()
