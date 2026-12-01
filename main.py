from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面

@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # 接待モードがONの場合
    if request.form.get("settai"):
        if hand is None:
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    # 接待モードがOFFの場合
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

        # じゃんけん処理
    is_win = False

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu)

# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name")
    birthday = request.form.get("birthday")

    result = 1
    result_message = "入力不備で占えませんでした"

    # 入力内容を確認
    if name and birthday:
        try:
            # 今日の日付を取得
            from datetime import date

            today = date.today()
            birth = date.fromisoformat(birthday)

            # 日付を整数に変換
            today_int = int(today.strftime("%Y%m%d"))
            birth_int = int(birth.strftime("%Y%m%d"))

            # 占い結果を計算
            diff = abs(today_int - birth_int)
            fortune = diff * len(name)

            results = [5, 1, 3, 2, 4]
            result = results[fortune % 5]

            messages = {
                5: "最高の一日になります！何事もうまくいくでしょう。",
                4: "良いことがありそうです。積極的に行動しましょう。",
                3: "平穏な一日です。いつも通りのペースを大切に。",
                2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
                1: "今日は無理をせず、ゆっくり休むのが吉です。"
            }

            result_message = messages[result]

        except ValueError:
            result = 1
            result_message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        result=result,
        result_message=result_message
    )

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)