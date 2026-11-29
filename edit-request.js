/* ===== 수정요청 ↔ 구글폼 연결 설정 =====
 * 사이트의 수정요청 페이지(request.html)가 이 설정으로 구글폼에 응답을 보냅니다.
 * 구글폼에 들어간 응답은 폼에 연결된 구글 시트로 자동으로 쌓입니다.
 *
 *  - action  : 폼 주소의 …/viewform 을 …/formResponse 로 바꾼 주소
 *  - entry.* : 각 질문의 entry 번호 (예: "entry.123456789")
 *              → 폼의 '사전 입력된 링크'에서 확인할 수 있습니다.
 * action 이 비어 있으면 수정요청 페이지에 "연결 준비 중" 안내가 표시됩니다.
 */
window.EDIT_FORM = {
  action: "https://docs.google.com/forms/d/e/1FAIpQLSe_QFgaxeugDmpHBOdPVlu_4rOO11T8HQbi-kucNWz7w17WKg/formResponse",
  entry: {
    type: "entry.1518430851",     // 1. 대회 구분 (대학생대회 / 중고생대회)
    event: "entry.989848309",    // 2. 대회명
    items: "entry.334904292",    // 3. 수정할 항목 (체크박스)
    content: "entry.2051203671",  // 4. 수정 내용
    name: "entry.518665970",     // 5. 요청자 이름
    org: "entry.1205004234",      // 6. 소속·직분
    contact: "entry.616711385"   // 7. 연락처
  },
  otherIsInput: false  // '기타'가 폼에서 '기타(직접 입력)' 옵션이면 true
};

/* 카드·안내 띠의 '수정요청' 버튼 (디자인은 src/site.css) → 수정요청 페이지로 이동 (대회 정보 자동 입력) */
(function () {

  // 캡처 단계에서 처리해 카드 클릭(선택) 동작과 겹치지 않게 함
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-edit-req]");
    if (!b) return;
    ev.preventDefault();
    ev.stopPropagation();
    var q = new URLSearchParams();
    if (b.dataset.type) q.set("type", b.dataset.type);
    if (b.dataset.event) q.set("event", b.dataset.event);
    q.set("from", location.pathname.split("/").pop() || "index.html");
    location.href = "request.html?" + q.toString();
  }, true);
})();
