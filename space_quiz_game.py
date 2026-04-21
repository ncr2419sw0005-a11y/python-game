import tkinter as tk
from tkinter import ttk, messagebox


CHAPTERS = [
    {
        "title": "1章 引力と軌道",
        "topics": "一般相対性理論・水星の近日点移動",
        "questions": [
            {
                "level": "小学生",
                "prompt": "地球のまわりを月が回っている大きな理由はどれ？",
                "choices": [
                    "地球が月を引っぱる力があるから",
                    "月が光っているから",
                    "宇宙に空気が多いから",
                    "月が四角いから",
                ],
                "answer": 0,
                "explanation": "これは引力のお話です。論文では gravity や gravitational attraction と書かれます。むずかしい言い方でも、意味は『大きいものどうしが引っぱり合う力』です。地球が月を引っぱるので、月は宇宙へまっすぐ飛んでいかず、地球のまわりを回ります。",
            },
            {
                "level": "中学生",
                "prompt": "太陽の近くを回る水星の軌道で、少しずつ向きがずれていく現象は何と呼ばれる？",
                "choices": [
                    "赤方偏移",
                    "近日点移動",
                    "核融合",
                    "宇宙膨張",
                ],
                "answer": 1,
                "explanation": "論文では perihelion precession と表現されます。『近日点』は太陽にいちばん近い場所、『移動』はその向きが少しずつずれることです。つまり、水星の細長い軌道が毎周回すこし回転していく、という意味です。",
            },
            {
                "level": "高校生",
                "prompt": "一般相対性理論では、重力は何として説明される？",
                "choices": [
                    "見えないひもの力",
                    "時間だけの流れ",
                    "時空のゆがみ",
                    "電気の力",
                ],
                "answer": 2,
                "explanation": "論文では spacetime curvature という言葉が使われます。これは『空間と時間のセットが曲がること』です。重い星があるとそのまわりの時空がへこみ、ほかの天体はその曲がった道にそって進むので、重力のように見えます。",
            },
            {
                "level": "大学生",
                "prompt": "水星の近日点移動をニュートン力学だけで完全には説明できず、一般相対性理論が成功した理由として最も適切なのはどれ？",
                "choices": [
                    "太陽の光度が毎年大きく変わるから",
                    "時空の計量が太陽質量で補正されるから",
                    "水星だけ電気を帯びているから",
                    "真空では運動方程式が使えないから",
                ],
                "answer": 1,
                "explanation": "論文では metric correction や Schwarzschild metric の効果として説明されます。やさしく言うと、『太陽の近くでは時空の形そのものを入れて計算しないと、ほんの少しのズレが出る』ということです。そのズレが水星の近日点移動の観測と合いました。",
            },
        ],
    },
    {
        "title": "2章 太陽系",
        "topics": "角運動量保存・星雲仮説・微惑星",
        "questions": [
            {
                "level": "小学生",
                "prompt": "フィギュアスケートの人が手を縮めると回る速さが上がるのに近い宇宙の考え方はどれ？",
                "choices": [
                    "角運動量保存",
                    "核分裂",
                    "反射",
                    "蒸発",
                ],
                "answer": 0,
                "explanation": "論文では conservation of angular momentum と書かれます。長い言葉ですが、『回る元気のようなものは、急には消えない』というイメージで大丈夫です。広がっていたガスが縮むと、くるくる回る速さが上がります。",
            },
            {
                "level": "中学生",
                "prompt": "星雲仮説では、太陽系は主に何からでき始めたと考える？",
                "choices": [
                    "氷だけ",
                    "巨大な岩ひとつ",
                    "回転するガスとちり",
                    "ブラックホール",
                ],
                "answer": 2,
                "explanation": "論文では solar nebula と呼ばれます。nebula は星雲、つまりガスやちりの雲です。そこから太陽ができ、残りの材料が円盤になって、惑星の材料になったと考えます。",
            },
            {
                "level": "高校生",
                "prompt": "微惑星とは何に近いもの？",
                "choices": [
                    "できかけの小さな天体",
                    "完成した銀河",
                    "光の粒だけ",
                    "超新星爆発そのもの",
                ],
                "answer": 0,
                "explanation": "論文では planetesimal という重要語が使われます。これは『惑星になる前の小さな材料のかたまり』です。砂粒が集まって雪玉が大きくなるように、微惑星どうしがぶつかって成長し、惑星へ近づきます。",
            },
            {
                "level": "大学生",
                "prompt": "原始惑星系円盤から惑星形成が進む過程で、角運動量輸送が重要になる主な理由はどれ？",
                "choices": [
                    "質量保存をなくすため",
                    "内側へ落ちる物質と外側へ広がる物質の再配置を起こすため",
                    "時間を止めるため",
                    "星の色を決めるため",
                ],
                "answer": 1,
                "explanation": "論文では angular momentum transport として議論されます。やさしく言うと、円盤の物質がそのままではうまく中心へ落ち込めないので、『回る勢い』を受け渡しする必要があるのです。そのやり取りが、太陽へ落ちるガスと外へ広がる物質の流れを作ります。",
            },
        ],
    },
    {
        "title": "3章 ロケット",
        "topics": "ツィオルコフスキーの公式・ホーマン遷移",
        "questions": [
            {
                "level": "小学生",
                "prompt": "ロケットが前に進むいちばん基本の理由はどれ？",
                "choices": [
                    "後ろへガスを強く出すから",
                    "羽で空をたたくから",
                    "宇宙が押してくれるから",
                    "光だけで進むから",
                ],
                "answer": 0,
                "explanation": "論文では exhaust velocity や momentum conservation がよく出ます。やさしく言うと、『後ろに何かを強く出すと、そのぶん前へ進む』です。風船を手放すと飛ぶのと同じ仲間の考え方です。",
            },
            {
                "level": "中学生",
                "prompt": "ツィオルコフスキーのロケット方程式で、速くなる量に強く関係するのはどれ？",
                "choices": [
                    "燃料を入れる前後の質量の比",
                    "機体の色",
                    "窓の数",
                    "発射台の高さだけ",
                ],
                "answer": 0,
                "explanation": "論文では mass ratio という言葉が出ます。これは『燃料をたくさん積んだ最初の重さ』と『燃料を使ったあとの軽さ』の比です。たくさん燃やして軽くなれるほど、ロケットは大きく速度を変えやすくなります。",
            },
            {
                "level": "高校生",
                "prompt": "ホーマン遷移とは何に使う代表的な方法？",
                "choices": [
                    "星の温度を測る方法",
                    "円に近い軌道どうしを少ない燃料で移る方法",
                    "ブラックホールを作る方法",
                    "重力を消す方法",
                ],
                "answer": 1,
                "explanation": "論文では Hohmann transfer orbit と書かれます。これは、二回の大きなエンジン噴射で軌道を移る基本の省エネルートです。『まっすぐ行く』よりも、楕円軌道をうまく使うことで燃料を節約できます。",
            },
            {
                "level": "大学生",
                "prompt": "理想ロケット方程式 Δv = ve ln(m0/mf) において、比推力向上が有利になる直接の理由として適切なのはどれ？",
                "choices": [
                    "噴射速度 ve が増え、同じ質量比でも得られる Δv が大きくなるから",
                    "重力定数 G が大きくなるから",
                    "軌道半径が必ず縮むから",
                    "ペイロード質量が自動でゼロになるから",
                ],
                "answer": 0,
                "explanation": "論文では specific impulse と effective exhaust velocity が重要語です。やさしく言うと、『燃料をどれだけじょうずに前進へ変えられるか』が高いほど、同じ量の燃料でも大きく速度を変えられます。だから高比推力エンジンは深宇宙探査で強みがあります。",
            },
        ],
    },
    {
        "title": "4章 星の一生",
        "topics": "E=mc²・核融合・HR図・質量欠損",
        "questions": [
            {
                "level": "小学生",
                "prompt": "太陽が光る大もとのしくみに近いものはどれ？",
                "choices": [
                    "核融合",
                    "氷がとけること",
                    "雷が落ちること",
                    "石が転がること",
                ],
                "answer": 0,
                "explanation": "論文では nuclear fusion と書かれます。これは『小さい原子どうしがくっついて、少しの質量が大きなエネルギーに変わる』ことです。太陽はその力で長いあいだ光り続けています。",
            },
            {
                "level": "中学生",
                "prompt": "E=mc² が教えている大事なことはどれ？",
                "choices": [
                    "質量はエネルギーに変わりうる",
                    "星は四角い",
                    "光は止まる",
                    "時間は同じ速さでしか進まない",
                ],
                "answer": 0,
                "explanation": "論文では mass-energy equivalence と呼ばれます。むずかしく見えても、『ほんの少しの質量でも、すごく大きなエネルギーになる』という意味です。c² がとても大きいので、太陽の光の源として十分なパワーになります。",
            },
            {
                "level": "高校生",
                "prompt": "HR図は主に何を並べて星の性質を比べる図？",
                "choices": [
                    "明るさと表面温度",
                    "重さとにおい",
                    "半径と国名",
                    "年齢と天気",
                ],
                "answer": 0,
                "explanation": "論文では Hertzsprung-Russell diagram と書かれます。星を『どれくらい明るいか』と『どれくらい熱いか』で地図のように置くと、主系列星や赤色巨星などのまとまりが見えて、星の進化の流れがわかります。",
            },
            {
                "level": "大学生",
                "prompt": "核融合で質量欠損が生じるとき、その差分は主に何として現れる？",
                "choices": [
                    "重力が消える",
                    "エネルギーとして放出される",
                    "星の位置だけが変わる",
                    "原子が存在しなくなる",
                ],
                "answer": 1,
                "explanation": "論文では mass defect と binding energy が重要です。やさしく言えば、『くっついたあとのほうが少しだけ軽く、その軽くなったぶんがエネルギーになって出る』です。これが恒星内部の強力なエネルギー源です。",
            },
        ],
    },
    {
        "title": "5章 ブラックホール",
        "topics": "Rs=2GM/c²・ホーキング放射・情報パラドックス",
        "questions": [
            {
                "level": "小学生",
                "prompt": "ブラックホールの説明としていちばん近いものはどれ？",
                "choices": [
                    "とても強い重力で光も逃げにくい天体",
                    "氷でできた星",
                    "音だけ出す雲",
                    "昼だけ見える惑星",
                ],
                "answer": 0,
                "explanation": "論文では black hole と event horizon がよく出ます。やさしく言うと、『あまりにも重力が強くて、ある境目の内側からは光さえ出にくい天体』です。その境目が事象の地平面です。",
            },
            {
                "level": "中学生",
                "prompt": "Rs=2GM/c² で表される Rs は何の半径？",
                "choices": [
                    "公転半径",
                    "シュバルツシルト半径",
                    "銀河半径",
                    "原子半径",
                ],
                "answer": 1,
                "explanation": "論文では Schwarzschild radius と書かれます。これは『その質量がどこまで縮むと、光も抜けにくい境目ができるか』の目安です。式はむずかしそうでも、質量が大きいほどその半径も大きくなります。",
            },
            {
                "level": "高校生",
                "prompt": "ホーキング放射の考え方として近いものはどれ？",
                "choices": [
                    "ブラックホール近くの量子効果で、少しずつエネルギーを失う",
                    "ブラックホールはいつも完全に何も出さない",
                    "太陽風が中から吹く",
                    "地球の磁場が作る",
                ],
                "answer": 0,
                "explanation": "論文では Hawking radiation と呼ばれます。やさしく言うと、『量子の世界のゆらぎのため、ブラックホールも少しずつ熱のようなものを出すかもしれない』という考えです。だから永遠にそのままとは限らないとされます。",
            },
            {
                "level": "大学生",
                "prompt": "情報パラドックスが問題になる中心的な理由はどれ？",
                "choices": [
                    "ブラックホール内部では温度が定義できないから",
                    "量子力学の情報保存と、蒸発後に情報が失われるように見える点が衝突するから",
                    "一般相対論では光速が無限大になるから",
                    "事象の地平面が観測できないから",
                ],
                "answer": 1,
                "explanation": "論文では black hole information paradox として有名です。かんたんに言うと、『物の細かい情報は本当に消えてよいのか？』という大問題です。量子力学では情報は勝手に消えない考え方が強いので、ブラックホール蒸発とどう両立するかが研究されています。",
            },
        ],
    },
    {
        "title": "6章 宇宙の大きさ",
        "topics": "ハッブルの法則・ダークエネルギー・大規模構造",
        "questions": [
            {
                "level": "小学生",
                "prompt": "遠くの銀河が私たちから遠ざかるように見える大きな理由はどれ？",
                "choices": [
                    "宇宙全体が広がっているから",
                    "地球が止まっているから",
                    "月が近いから",
                    "星が眠るから",
                ],
                "answer": 0,
                "explanation": "論文では cosmic expansion と言います。やさしく言うと、『銀河が空間の中をただ走っているだけでなく、空間そのものが広がっている』という見方です。風船に点を打ってふくらませるたとえがよく使われます。",
            },
            {
                "level": "中学生",
                "prompt": "ハッブルの法則が表す関係として正しいのはどれ？",
                "choices": [
                    "遠い銀河ほど、より速く遠ざかるように見える",
                    "近い銀河ほど光らない",
                    "星は必ず同じ速さで動く",
                    "銀河は全部こちらへ来る",
                ],
                "answer": 0,
                "explanation": "論文では Hubble-Lemaitre law と表現されます。意味は『距離が大きいほど後退速度も大きい』です。宇宙が均一にのびると、遠くのものほどのびる量も大きくなるので、この関係が現れます。",
            },
            {
                "level": "高校生",
                "prompt": "宇宙の加速膨張を説明する候補としてよく出るのはどれ？",
                "choices": [
                    "ダークエネルギー",
                    "海の水",
                    "火山ガス",
                    "地球の自転",
                ],
                "answer": 0,
                "explanation": "論文では dark energy として扱われます。まだ正体はよくわかっていませんが、『宇宙の広がりをもっと速くしているように見える成分』として導入されます。見えないけれど、観測結果を説明するために重要です。",
            },
            {
                "level": "大学生",
                "prompt": "大規模構造の観測が宇宙論で重要なのはなぜ？",
                "choices": [
                    "銀河の並び方が、初期ゆらぎや物質密度の情報を残しているから",
                    "星座を決めるためだけ",
                    "惑星の海を直接測るため",
                    "太陽の核反応を止めるため",
                ],
                "answer": 0,
                "explanation": "論文では large-scale structure や matter power spectrum が使われます。やさしく言えば、『銀河がどんな網目状に集まっているかを見ると、昔の宇宙にどんな小さなムラがあり、どれくらい物質があったかがわかる』ということです。",
            },
        ],
    },
    {
        "title": "7章 宇宙探査",
        "topics": "重力アシスト・カルマンフィルター・軌道決定",
        "questions": [
            {
                "level": "小学生",
                "prompt": "宇宙船が惑星の近くをうまく通って速さを変える方法はどれ？",
                "choices": [
                    "重力アシスト",
                    "日焼け",
                    "冷凍保存",
                    "音波通信",
                ],
                "answer": 0,
                "explanation": "論文では gravity assist や swing-by と呼ばれます。やさしく言うと、『惑星の動きから少し元気をもらって、向きや速さを変える』方法です。燃料を節約しながら遠くまで行けるので、探査機で大活躍します。",
            },
            {
                "level": "中学生",
                "prompt": "カルマンフィルターが得意なのはどれ？",
                "choices": [
                    "少しノイズのある観測から、今の状態をうまく推定すること",
                    "星を新しく作ること",
                    "重力を止めること",
                    "地球の季節を変えること",
                ],
                "answer": 0,
                "explanation": "論文では state estimation や Kalman filter がよく出ます。やさしく言うと、『ちょっとまちがいをふくむ測定値から、本当の位置や速さをうまく予想する計算法』です。探査機のナビにとても大切です。",
            },
            {
                "level": "高校生",
                "prompt": "軌道決定とは何を決める作業？",
                "choices": [
                    "探査機や天体の現在の軌道要素",
                    "星の名前だけ",
                    "望遠鏡の色",
                    "宇宙服のサイズ",
                ],
                "answer": 0,
                "explanation": "論文では orbit determination と書かれます。つまり、『観測データから、どの道をどんな速さで進んでいるかを計算すること』です。位置、速度、軌道の形をできるだけ正確に求めるのが目的です。",
            },
            {
                "level": "大学生",
                "prompt": "カルマンフィルターで観測更新が重要なのはなぜ？",
                "choices": [
                    "予測だけでは誤差がたまり、観測で共分散を縮めながら状態推定を修正するため",
                    "観測すると必ず燃料が増えるため",
                    "運動方程式が不要になるため",
                    "重力アシストが自動で起こるため",
                ],
                "answer": 0,
                "explanation": "論文では prediction step と update step、covariance が基本語です。やさしく言うと、『先の予想だけではだんだんズレるので、実際の観測で答え合わせしながらズレの見積もりも小さくしていく』ということです。",
            },
        ],
    },
    {
        "title": "8章 宇宙の始まり",
        "topics": "インフレーション・BAO・宇宙論パラメータ",
        "questions": [
            {
                "level": "小学生",
                "prompt": "宇宙がはじめにものすごく急に広がったという考えは何？",
                "choices": [
                    "インフレーション",
                    "潮の満ち引き",
                    "重力アシスト",
                    "質量欠損",
                ],
                "answer": 0,
                "explanation": "論文では cosmic inflation と書かれます。やさしく言うと、『生まれたばかりの宇宙が、一瞬でとても大きく広がった』という考え方です。宇宙がなぜ今とても広くてなめらかに見えるかを説明する助けになります。",
            },
            {
                "level": "中学生",
                "prompt": "BAO は宇宙の何の名残として考えられる？",
                "choices": [
                    "初期宇宙の音波のようなゆらぎ",
                    "ブラックホールの表面",
                    "地球の地震",
                    "惑星の磁石",
                ],
                "answer": 0,
                "explanation": "論文では baryon acoustic oscillation の略で BAO と書きます。『baryon』は普通の物質、『acoustic』は音です。つまり、初期宇宙で起きた音波のような波のあとが、銀河の分布に少し残っているという考えです。",
            },
            {
                "level": "高校生",
                "prompt": "宇宙論パラメータに入るものとして適切なのはどれ？",
                "choices": [
                    "ハッブル定数や物質密度パラメータ",
                    "教室の人数",
                    "ロケットの窓の厚さだけ",
                    "星の名前の数",
                ],
                "answer": 0,
                "explanation": "論文では cosmological parameters と呼ばれます。宇宙の広がる速さ、物質の多さ、ダークエネルギーの割合など、宇宙全体の性質を数字で表したものです。宇宙の『プロフィール』に近いです。",
            },
            {
                "level": "大学生",
                "prompt": "BAO が標準尺として有用なのはなぜ？",
                "choices": [
                    "初期宇宙で決まった特徴的なスケールが、後の銀河分布にも統計的に残るから",
                    "どの星も同じ明るさだから",
                    "重力定数が観測ごとに変わるから",
                    "波長がゼロになるから",
                ],
                "answer": 0,
                "explanation": "論文では standard ruler という表現が使われます。やさしく言うと、『昔の宇宙で作られた“ものさし”の長さがあとまで残るので、それを見れば宇宙の広がり方を測れる』ということです。BAO は距離測定の大事な手がかりです。",
            },
        ],
    },
    {
        "title": "9章 宇宙人は？",
        "topics": "ドレイク方程式・フェルミパラドックス・Great Filter",
        "questions": [
            {
                "level": "小学生",
                "prompt": "宇宙人がいるか考えるとき、まず大事なのはどれ？",
                "choices": [
                    "星や惑星がたくさんあることを知ること",
                    "雲の形を数えることだけ",
                    "地球を止めること",
                    "月を四角くすること",
                ],
                "answer": 0,
                "explanation": "論文や研究では、生命が生まれそうな星や惑星の数を見積もることが出発点になります。やさしく言うと、『住めそうな場所がたくさんあるなら、どこかに仲間がいるかも』と考えるわけです。",
            },
            {
                "level": "中学生",
                "prompt": "ドレイク方程式は何をざっくり見積もる式？",
                "choices": [
                    "交信できる文明の数",
                    "太陽の色",
                    "ブラックホールの温度だけ",
                    "地球の海の深さ",
                ],
                "answer": 0,
                "explanation": "論文では Drake equation と書かれます。これは、星の数、惑星の割合、生命が生まれる割合などをかけ合わせて、『連絡できる文明がどれくらいいそうか』を考える式です。答えをぴったり出すより、考える枠組みを与えてくれます。",
            },
            {
                "level": "高校生",
                "prompt": "フェルミパラドックスの核心はどれ？",
                "choices": [
                    "宇宙に文明が多そうなのに、まだはっきり見つからない",
                    "宇宙船は必ず壊れる",
                    "重力は存在しない",
                    "銀河は一つしかない",
                ],
                "answer": 0,
                "explanation": "論文では Fermi paradox と呼ばれます。やさしく言うと、『そんなにたくさんいるなら、なぜまだ見つからないの？』という疑問です。文明の寿命、距離、通信方法のむずかしさなど、いろいろな仮説が考えられます。",
            },
            {
                "level": "大学生",
                "prompt": "Great Filter 仮説が示唆するものとして最も近いのはどれ？",
                "choices": [
                    "生命から高度文明までのどこかに、通り抜けにくい非常に難しい段階がある",
                    "宇宙人は必ず海に住む",
                    "すべての文明が同じ年齢である",
                    "通信速度は無限である",
                ],
                "answer": 0,
                "explanation": "論文では Great Filter と言われます。かんたんに言うと、『生命が生まれても、知的文明になったり長く続いたりするのはとても難しいのかもしれない』という考えです。その難所が過去にあるのか未来にあるのかで、意味が大きく変わります。",
            },
        ],
    },
    {
        "title": "10章 宇宙の未来",
        "topics": "状態方程式w・ビッグリップ・ループ量子重力・マルチバース",
        "questions": [
            {
                "level": "小学生",
                "prompt": "宇宙の未来を考えるとき、科学者が気にすることとして近いのはどれ？",
                "choices": [
                    "宇宙がこれからどう広がるか",
                    "えんぴつの長さだけ",
                    "雲の味",
                    "教室の窓の数",
                ],
                "answer": 0,
                "explanation": "宇宙論の論文では expansion history という考えが大切です。やさしく言うと、『宇宙がこの先ゆっくり広がるのか、どんどん速く広がるのか』を見るということです。未来の運命に直結します。",
            },
            {
                "level": "中学生",
                "prompt": "ビッグリップ仮説では最後に何が起こると考える？",
                "choices": [
                    "膨張が強すぎて、銀河や星や原子の結びつきまでほどける",
                    "宇宙が急に氷だけになる",
                    "太陽が二つになる",
                    "時間が止まって何も動かない",
                ],
                "answer": 0,
                "explanation": "論文では Big Rip と書かれます。これは『宇宙の広がる力が強すぎて、だんだん小さなまとまりまで引きはがされるかもしれない』という仮説です。かなり極端な未来予想ですが、ダークエネルギーの性質しだいで検討されます。",
            },
            {
                "level": "高校生",
                "prompt": "状態方程式パラメータ w は、宇宙論では主に何の比を表す？",
                "choices": [
                    "圧力とエネルギー密度の関係",
                    "星の数と惑星の数",
                    "光の色と音の高さ",
                    "半径と体積だけ",
                ],
                "answer": 0,
                "explanation": "論文では equation-of-state parameter w と書かれます。やさしく言えば、『その成分がどんな押し方をして宇宙の広がりに影響するかを表す数字』です。w の値によって、加速膨張の未来予想が変わります。",
            },
            {
                "level": "大学生",
                "prompt": "ループ量子重力やマルチバースの議論が宇宙の未来研究で注目される理由として近いのはどれ？",
                "choices": [
                    "一般相対論だけでは扱いにくい極限で、時空の量子的性質や宇宙全体の可能な分岐を考えるため",
                    "惑星の名前を簡単に覚えるため",
                    "すべての観測誤差をゼロにするため",
                    "太陽系を二次元にするため",
                ],
                "answer": 0,
                "explanation": "論文では loop quantum gravity や multiverse hypothesis といった語が使われます。かんたんに言うと、『とても極端な未来や宇宙の始まりを考えると、時空そのものの細かい性質や、ほかの宇宙の可能性まで視野に入る』ということです。まだ研究途中ですが、未来像を広げる大きなテーマです。",
            },
        ],
    },
]


class SpaceQuizGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("宇宙まるごと探検クイズ")
        self.root.geometry("1200x760")
        self.root.minsize(980, 680)

        self.current_chapter_index = 0
        self.current_question_index = 0
        self.total_correct = 0
        self.total_answered = 0
        self.chapter_results = {
            chapter["title"]: {"correct": 0, "answered": 0} for chapter in CHAPTERS
        }

        self.selected_choice = tk.IntVar(value=-1)
        self.answer_revealed = False

        self._build_style()
        self._build_layout()
        self._load_chapter(0)

    def _build_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Sidebar.TFrame", background="#0b1f33")
        style.configure("Main.TFrame", background="#f4f7fb")
        style.configure("Header.TLabel", background="#f4f7fb", foreground="#12314a", font=("Yu Gothic UI", 20, "bold"))
        style.configure("Body.TLabel", background="#f4f7fb", foreground="#23394d", font=("Yu Gothic UI", 11))
        style.configure("Info.TLabel", background="#e8f1fb", foreground="#12314a", font=("Yu Gothic UI", 11))
        style.configure("Choice.TRadiobutton", background="#ffffff", foreground="#203447", font=("Yu Gothic UI", 12))
        style.configure("Primary.TButton", font=("Yu Gothic UI", 11, "bold"))
        style.configure("Chapter.TButton", font=("Yu Gothic UI", 10))

    def _build_layout(self) -> None:
        self.root.configure(bg="#f4f7fb")
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        sidebar = ttk.Frame(self.root, style="Sidebar.TFrame", padding=16)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.columnconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=0)

        main = ttk.Frame(self.root, style="Main.TFrame", padding=18)
        main.grid(row=0, column=1, sticky="nsew")
        main.columnconfigure(0, weight=1)
        main.rowconfigure(3, weight=1)

        title = tk.Label(
            sidebar,
            text="もくじ",
            bg="#0b1f33",
            fg="#f7fbff",
            font=("Yu Gothic UI", 18, "bold"),
            anchor="w",
        )
        title.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        subtitle = tk.Label(
            sidebar,
            text="宇宙クイズ 10章\n小学生から大学生レベルまで",
            bg="#0b1f33",
            fg="#bdd6ee",
            font=("Yu Gothic UI", 10),
            justify="left",
            anchor="w",
        )
        subtitle.grid(row=1, column=0, sticky="ew", pady=(0, 12))

        self.chapter_buttons = []
        for idx, chapter in enumerate(CHAPTERS):
            btn = tk.Button(
                sidebar,
                text=f"{chapter['title']}\n{chapter['topics']}",
                bg="#16324d",
                fg="white",
                activebackground="#24507a",
                activeforeground="white",
                justify="left",
                wraplength=250,
                relief="flat",
                padx=10,
                pady=8,
                command=lambda i=idx: self._load_chapter(i),
            )
            btn.grid(row=2 + idx, column=0, sticky="ew", pady=4)
            self.chapter_buttons.append(btn)

        self.score_label = tk.Label(
            sidebar,
            text="総合スコア 0 / 0",
            bg="#0b1f33",
            fg="#ffd479",
            font=("Yu Gothic UI", 12, "bold"),
            anchor="w",
        )
        self.score_label.grid(row=12, column=0, sticky="ew", pady=(16, 6))

        self.chapter_score_label = tk.Label(
            sidebar,
            text="この章 0 / 0",
            bg="#0b1f33",
            fg="#d9e9f6",
            font=("Yu Gothic UI", 10),
            anchor="w",
        )
        self.chapter_score_label.grid(row=13, column=0, sticky="ew")

        self.chapter_title_label = ttk.Label(main, text="", style="Header.TLabel")
        self.chapter_title_label.grid(row=0, column=0, sticky="ew")

        self.chapter_topics_label = ttk.Label(main, text="", style="Body.TLabel")
        self.chapter_topics_label.grid(row=1, column=0, sticky="ew", pady=(0, 12))

        self.progress_label = ttk.Label(main, text="", style="Info.TLabel", padding=10)
        self.progress_label.grid(row=2, column=0, sticky="ew", pady=(0, 12))

        content = tk.Frame(main, bg="#ffffff", bd=1, relief="solid")
        content.grid(row=3, column=0, sticky="nsew")
        content.columnconfigure(0, weight=1)
        content.rowconfigure(3, weight=1)

        self.level_label = tk.Label(
            content,
            text="",
            bg="#ffe8b3",
            fg="#704900",
            font=("Yu Gothic UI", 11, "bold"),
            padx=10,
            pady=4,
        )
        self.level_label.grid(row=0, column=0, sticky="w", padx=18, pady=(18, 8))

        self.question_label = tk.Label(
            content,
            text="",
            bg="#ffffff",
            fg="#16324d",
            font=("Yu Gothic UI", 16, "bold"),
            justify="left",
            wraplength=820,
            anchor="w",
        )
        self.question_label.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 16))

        self.choice_frame = tk.Frame(content, bg="#ffffff")
        self.choice_frame.grid(row=2, column=0, sticky="ew", padx=18)
        self.choice_frame.columnconfigure(0, weight=1)

        self.explanation_text = tk.Text(
            content,
            height=11,
            wrap="word",
            bg="#eef6ff",
            fg="#12314a",
            relief="flat",
            font=("Yu Gothic UI", 11),
            padx=12,
            pady=12,
        )
        self.explanation_text.grid(row=3, column=0, sticky="nsew", padx=18, pady=18)
        self.explanation_text.insert("1.0", "答え合わせをすると、ここにやさしい解説が出ます。")
        self.explanation_text.config(state="disabled")

        button_row = tk.Frame(main, bg="#f4f7fb")
        button_row.grid(row=4, column=0, sticky="ew", pady=(14, 0))

        self.check_button = ttk.Button(
            button_row, text="答え合わせ", style="Primary.TButton", command=self._check_answer
        )
        self.check_button.pack(side="left", padx=(0, 8))

        self.next_button = ttk.Button(
            button_row, text="次の問題", style="Primary.TButton", command=self._next_question
        )
        self.next_button.pack(side="left", padx=(0, 8))

        self.reset_button = ttk.Button(
            button_row, text="この章を最初から", style="Primary.TButton", command=self._reset_chapter
        )
        self.reset_button.pack(side="right")

    def _load_chapter(self, chapter_index: int) -> None:
        self.current_chapter_index = chapter_index
        self.current_question_index = 0
        self.answer_revealed = False
        self.selected_choice.set(-1)

        for idx, btn in enumerate(self.chapter_buttons):
            btn.configure(bg="#24507a" if idx == chapter_index else "#16324d")

        chapter = CHAPTERS[chapter_index]
        self.chapter_title_label.config(text=chapter["title"])
        self.chapter_topics_label.config(
            text=f"テーマ: {chapter['topics']}\n各章に 小学生 / 中学生 / 高校生 / 大学生 レベルの問題があります。"
        )
        self._refresh_score_labels()
        self._show_question()

    def _show_question(self) -> None:
        chapter = CHAPTERS[self.current_chapter_index]
        question = chapter["questions"][self.current_question_index]

        self.selected_choice.set(-1)
        self.answer_revealed = False

        self.progress_label.config(
            text=(
                f"問題 {self.current_question_index + 1} / {len(chapter['questions'])}   "
                f"章テーマ: {chapter['topics']}"
            )
        )
        self.level_label.config(text=f"レベル: {question['level']}")
        self.question_label.config(text=question["prompt"])

        for widget in self.choice_frame.winfo_children():
            widget.destroy()

        for idx, choice in enumerate(question["choices"]):
            radio = ttk.Radiobutton(
                self.choice_frame,
                text=choice,
                value=idx,
                variable=self.selected_choice,
                style="Choice.TRadiobutton",
            )
            radio.grid(row=idx, column=0, sticky="ew", pady=6)

        self._set_explanation("答え合わせをすると、ここにやさしい解説が出ます。")

    def _set_explanation(self, text: str) -> None:
        self.explanation_text.config(state="normal")
        self.explanation_text.delete("1.0", "end")
        self.explanation_text.insert("1.0", text)
        self.explanation_text.config(state="disabled")

    def _check_answer(self) -> None:
        if self.answer_revealed:
            return

        selected = self.selected_choice.get()
        if selected < 0:
            messagebox.showinfo("未選択", "選択肢をひとつ選んでください。")
            return

        chapter = CHAPTERS[self.current_chapter_index]
        question = chapter["questions"][self.current_question_index]
        correct = selected == question["answer"]
        self.answer_revealed = True

        chapter_state = self.chapter_results[chapter["title"]]
        chapter_state["answered"] += 1
        self.total_answered += 1

        if correct:
            chapter_state["correct"] += 1
            self.total_correct += 1
            prefix = "正解です。\n\n"
        else:
            correct_text = question["choices"][question["answer"]]
            prefix = f"今回はちがいました。正しい答えは『{correct_text}』です。\n\n"

        explanation = prefix + question["explanation"]
        self._set_explanation(explanation)
        self._refresh_score_labels()

    def _next_question(self) -> None:
        chapter = CHAPTERS[self.current_chapter_index]

        if not self.answer_revealed:
            messagebox.showinfo("確認", "先に答え合わせをしてください。")
            return

        if self.current_question_index + 1 < len(chapter["questions"]):
            self.current_question_index += 1
            self._show_question()
            return

        result = self.chapter_results[chapter["title"]]
        messagebox.showinfo(
            "章クリア",
            f"{chapter['title']} を最後まで遊びました。\nこの章の累計スコア: {result['correct']} / {result['answered']}",
        )

    def _refresh_score_labels(self) -> None:
        chapter = CHAPTERS[self.current_chapter_index]
        result = self.chapter_results[chapter["title"]]
        self.score_label.config(text=f"総合スコア {self.total_correct} / {self.total_answered}")
        self.chapter_score_label.config(text=f"この章 {result['correct']} / {result['answered']}")

    def _reset_chapter(self) -> None:
        chapter = CHAPTERS[self.current_chapter_index]
        self.chapter_results[chapter["title"]] = {"correct": 0, "answered": 0}
        self.current_question_index = 0
        self.answer_revealed = False
        self.selected_choice.set(-1)
        self._recalculate_total_score()
        self._refresh_score_labels()
        self._show_question()

    def _recalculate_total_score(self) -> None:
        self.total_correct = sum(item["correct"] for item in self.chapter_results.values())
        self.total_answered = sum(item["answered"] for item in self.chapter_results.values())


def main() -> None:
    root = tk.Tk()
    SpaceQuizGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
