from flask import Flask, request, redirect

app = Flask(__name__)

# 친구들의 대화방 데이터 저장소
guestbook = []

# 🚫 차단할 혐오 표현 목록
BAD_WORDS = ["바보", "멍청이", "메롱", "욕설1", "욕설2"] 

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # 관리자 삭제 기능
        delete_idx = request.form.get('delete_idx')
        if delete_idx is not None:
            del guestbook[int(delete_idx)]
            return redirect('/')

        # 새로운 메시지 등록
        name = request.form.get('name')
        comment = request.form.get('comment')
        
        if name and comment:
            for word in BAD_WORDS:
                if word in comment:
                    return f"<script>alert('혐오 발언은 사용하실 수 없습니다. 예쁜 말을 사용해 주세요!'); window.history.back();</script>"
            guestbook.insert(0, {"name": name, "comment": comment})
        return redirect('/')

    message = "미래의 나는 오늘의 내가 만든 습관들의 합입니다. 현재가 곧 미래다!"
    
    # 🗓️ 생활 습관 데이터
    habits = [
        ("아침", "이부자리 정리 & 물 한 잔", "작은 성취감 형성"),
        ("학교", "선생님과 친구들에게 먼저 인사하기", "사회성 향상"),
        ("저녁", "10분간 감사 일기 기록", "긍정적 사고 형성"),
        ("공통", "디지털 디톡스 (1시간 폰 끄기)", "집중력 확보")
    ]

    # 대화방 HTML 생성
    comments_html = ""
    for i, g in enumerate(guestbook):
        comments_html += f"""
        <div style='border-bottom:1px solid #eee; padding:10px; display:flex; justify-content:space-between; align-items:center;'>
            <span><strong>{g['name']}:</strong> {g['comment']}</span>
            <form method='POST' style='margin:0;'>
                <input type='hidden' name='delete_idx' value='{i}'>
                <button type='submit' style='background:#ff9f43; color:white; border:none; padding:3px 8px; border-radius:5px; font-size:11px; cursor:pointer;'>삭제</button>
            </form>
        </div>
        """

    html_content = f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>채연 프랜즈 컴퍼니 - 슬라임&미래 연구소</title>
        <style>
            body {{ font-family: 'Malgun Gothic', sans-serif; background-color: #fdf6f9; color: #444; margin: 0; padding: 20px; line-height: 1.6; }}
            .container {{ max-width: 850px; margin: auto; background: white; padding: 40px; border-radius: 30px; box-shadow: 0 15px 35px rgba(255,182,193,0.2); border: 2px solid #ffdae0; }}
            
            /* 애니메이션 */
            @keyframes floating {{ 0% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-10px); }} 100% {{ transform: translateY(0px); }} }}
            @keyframes rainbow {{ 0% {{ color: #ff6b81; }} 33% {{ color: #ff9f43; }} 66% {{ color: #54a0ff; }} 100% {{ color: #ff6b81; }} }}

            .main-title {{ color: #ff6b81; text-align: center; font-size: 2.5em; margin-bottom: 10px; animation: rainbow 3s infinite; }}
            .sub-title {{ text-align: center; font-size: 1.2em; font-weight: bold; color: #555; animation: floating 2s infinite; display: block; margin-bottom: 30px; }}
            
            .section {{ background: #fffafa; border: 1px solid #ffe4e1; padding: 25px; border-radius: 15px; margin-bottom: 25px; }}
            .section-title {{ color: #ff4757; font-weight: bold; font-size: 1.2em; margin-bottom: 15px; display: block; border-left: 5px solid #ff4757; padding-left: 10px; }}
            
            /* 슬라임 가이드 스타일 */
            .guide-box {{ background: white; padding: 15px; border-radius: 10px; border: 1px dashed #ffb6c1; margin-bottom: 10px; }}
            .check-list {{ list-style: none; padding: 0; }}
            .check-list li::before {{ content: "✅ "; }}
            
            table {{ width: 100%; border-collapse: collapse; margin-top: 10px; background: white; }}
            th, td {{ border: 1px solid #ffd1dc; padding: 12px; text-align: center; }}
            th {{ background: #ffefef; color: #ff4757; }}

            .board {{ background: #ffffff; padding: 20px; border-radius: 15px; border: 1px solid #ddd; }}
            input, textarea {{ width: 95%; padding: 10px; margin-bottom: 10px; border: 1px solid #ddd; border-radius: 8px; }}
            button.main-btn {{ background: #ff6b81; color: white; border: none; padding: 12px 25px; border-radius: 8px; cursor: pointer; font-weight: bold; width: 100%; }}
            
            .footer-msg {{ font-size: 1.2em; color: #ff4757; font-weight: bold; text-align: center; margin-top: 40px; padding: 20px; background: #fff0f3; border-radius: 50px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1 class="main-title">🌟 채연 프랜즈 컴퍼니 🌟</h1>
            <div class="sub-title">"CEO 김채연 회장님과 함께 미래를 준비하는 아지트"</div>

            <!-- ① 슬라임 연구소: 유행 & 구별법 -->
            <div class="section">
                <span class="section-title">✨ 지금 유행! 슬라임 완전 정복</span>
                <div class="guide-box">
                    <strong>🔍 진짜 vs 가짜 슬라임 구별법</strong>
                    <ul class="check-list">
                        <li><strong>KC 인증마크:</strong> 어린이 안전 인증 마크가 있는지 꼭 확인하세요!</li>
                        <li><strong>향기:</strong> 가짜는 독한 고무 냄새가 나지만, 진짜는 향기롭고 부드러워요.</li>
                        <li><strong>신축성:</strong> 끊어지지 않고 투명하게 늘어나는 것이 고품질 슬라임입니다.</li>
                    </ul>
                </div>
                <div class="guide-box">
                    <strong>📦 구매 및 배송 확인 방법</strong>
                    <p>1. <strong>선택:</strong> 회장님이 엄선한 안전 슬라임을 골라주세요.<br>
                       2. <strong>주문:</strong> 용돈 기입장을 확인한 후 계획적으로 주문해요.<br>
                       3. <strong>배송:</strong> 평균 2~3일 소요! (게시판에 '배송문의'라고 남기면 회장님이 확인해 드려요)</p>
                </div>
            </div>

            <!-- ② 미래 연구소 -->
            <div class="section">
                <span class="section-title">🚀 CEO 채연의 미래 연구소</span>
                <p>로봇과 친구가 되는 <strong>AI 윤리 가이드</strong>, 지구를 살리는 <strong>환경 전문가</strong>를 꿈꿉니다!</p>
            </div>

            <!-- ③ 습관 루틴 -->
            <div class="section">
                <span class="section-title">🗓️ 미래 인재 생활 습관 루틴</span>
                <table>
                    <tr><th>시간대</th><th>실천 습관</th><th>기대 효과</th></tr>
                    {"".join([f"<tr><td>{h[0]}</td><td>{h[1]}</td><td>{h[2]}</td></tr>" for h in habits])}
                </table>
            </div>

            <!-- ④ 소통 공간 -->
            <div class="section">
                <span class="section-title">🛡️ 클린 소통 게시판</span>
                <div class="board">
                    <form method="POST">
                        <input type="text" name="name" placeholder="친구 닉네임" required>
                        <textarea name="comment" placeholder="슬라임 후기나 고민을 예쁜 말로 남겨주세요!" rows="3" required></textarea>
                        <button type="submit" class="main-btn">메시지 등록</button>
                    </form>
                    <div style="margin-top:20px; max-height:200px; overflow-y:auto; border-top:1px solid #ff6b81;">
                        {comments_html if guestbook else "<p style='color:#999;'>선량한 친구들의 소통을 기다립니다!</p>"}
                    </div>
                </div>
            </div>

            <div class="footer-msg">
                "{message}"
            </div>
            <p style="text-align:center; color:#999; font-size:0.8em; margin-top:20px;">© 2026 Chae-Yeon Friends Company.</p>
        </div>
    </body>
    </html>
    """
    return html_content

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)