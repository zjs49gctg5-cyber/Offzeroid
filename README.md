# offzeroid_singer（オフゼロイド）

**初めての方は、無料アプリ [Applio Desktop](https://applio.org/download/) とモデルの2ファイルだけで試せます。** 第1章の手順は画面操作だけで完結します。

## ご利用にあたって

**本モデル、同梱ツール、音声素材などの配布物一式、および生成した音声やそれを使った作品の取り扱いは、すべて利用者ご自身の責任で行ってください。**

ダウンロード、インストール、使用、改変、公開、再配布など、すべての行為が対象です。使用する素材の利用条件や第三者の権利を事前に確認してください。この注意書きは、改変や再配布を許可するものではありません。

## ダウンロード

**[offzeroid_singer.zip をダウンロード（v0.0.0・約202 MiB）](https://github.com/zjs49gctg5-cyber/Offzeroid/releases/download/v0.0.0/offzeroid_singer.zip)**

直接ダウンロードできない場合は、[リリースページ](https://github.com/zjs49gctg5-cyber/Offzeroid/releases/tag/v0.0.0) の **Assets** から `offzeroid_singer.zip` を選んでください。「Code → Download ZIP」と「Source code (zip)」にはモデルが含まれません。

ソースから使う場合は、配布用ZIPから `offzeroid_singer.pth` と `offzeroid_singer.index` の2ファイルを取り出し、このREADMEと同じ階層に置いてください。起動ファイルと `tool` フォルダはそのまま使えます。

| やりたいこと                                 | 使うもの                               |
| -------------------------------------------- | -------------------------------------- |
| 元の歌い回しを活かして声を変える             | 第1章のApplio Desktopとモデル          |
| しゃくりや語尾の揺れ、サ行、息継ぎも調整する | 第2章の歌い方変換ツールと第3章の設定例 |

## 1. アプリで声を変換する

### ① 配布用ZIPを展開する

- **Windows**　`offzeroid_singer.zip` を右クリックし、「すべて展開」→「展開」を選びます。
- **Mac**　`offzeroid_singer.zip` をダブルクリックします。すでにフォルダができていたら、そのまま開きます。

展開したフォルダの中に、次の2つがあることを確認してください。あとでアプリから選ぶので、フォルダを開いておくと便利です。

- `offzeroid_singer.pth`　声のモデル本体
- `offzeroid_singer.index`　声の特徴を補うデータ

この2つはダブルクリックしてもアプリは起動しません。同梱の `start_windows.bat` と `start_mac.command` は第2章で使います。

### ② Applio Desktopをダウンロードする

**[Applioの公式ダウンロードページを開く](https://applio.org/download/)**

「Applio Desktop」を選び、お使いのパソコンに合うファイルを1つだけダウンロードします。下のリンクからは公式配布版 v1.1.1 を直接ダウンロードできます。最新版が必要な場合やリンクが開かない場合は、上の公式ページを使ってください。

| お使いのパソコン                | 公式ページで選ぶもの                     | 直接ダウンロード                                                                                                          |
| ------------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Windows 10・11（64ビット、x64） | Windows → Download (.exe)                | [Windows版を入手](https://github.com/IAHispano/Applio-App/releases/download/v1.1.1/Applio_1.1.1_x64-setup.exe)            |
| Mac（M1、M2、M3、M4など）       | macOS → Download → Apple Silicon (arm64) | [Apple製チップ搭載Mac版を入手](https://github.com/IAHispano/Applio-App/releases/download/v1.1.1/Applio_1.1.1_aarch64.dmg) |
| Mac（Intel）                    | macOS → Download → Intel Mac (x64)       | [Intel Mac版を入手](https://github.com/IAHispano/Applio-App/releases/download/v1.1.1/Applio_1.1.1_x64.dmg)                |

Macの種類が分からない場合は、画面左上のAppleメニューから「このMacについて」を開いてください。「チップ」にApple Mシリーズが表示されたらApple製チップ搭載Mac版、「プロセッサ」にIntelと表示されたらIntel Mac版です。Mac版はmacOS 12以降が対象です。

### ③ アプリをインストールして起動する

- **Windows**　ダウンロードした `.exe` を開き、画面の案内に沿ってインストールします。インストール先は自分がファイルを保存できる場所を選びます。完了したらスタートメニューから「Applio」を起動します。
- **Mac**　ダウンロードした `.dmg` を開き、Applioを「アプリケーション」フォルダにドラッグします。Finderの「アプリケーション」からApplioを起動します。

初回は利用条件を確認し、インターネットに接続したまま自動セットアップの完了を待ちます。必要なファイルの取得中はアプリを閉じずにお待ちください。途中で失敗した場合は、エラー内容を確認し、表示されていれば「Install / Repair」で再試行できます。

[画像付きの公式インストールガイド（英語）](https://docs.applio.org/getting-started/installation/)

### ④ オフゼロイドの声を登録する

1. 左側の **Models** を開き、**Download Models** を選びます。
2. **Upload Model Files** のファイル選択欄で、①のフォルダから `offzeroid_singer.pth` を選び、**Save File** を押します。
3. 保存が終わったら、同じ手順で `offzeroid_singer.index` も保存します。
4. **Model Library** に戻って一覧を更新します。**offzeroid_singer** が表示されたら登録完了です。**Use** が表示されていれば、そこから変換画面を開けます。

ZIPは展開した状態で使います。URLを貼る「Download from Link」の欄は使いません。

[画像付きの公式モデル登録ガイド（英語）](https://docs.applio.org/getting-started/installing-inference-models/)

### ⑤ まず10〜20秒の声で試す

スマホなどで自分の話し声や歌声を録音したものでも試せます。初回は、伴奏のない短いWAVファイルがおすすめです。

1. **Convert Audio**（音声変換）を開き、1ファイルを変換するモードを選びます。バージョンによっては **Inference** と表示されます。
2. **Model** で `offzeroid_singer.pth`、**Index** で `offzeroid_singer.index` を選びます。自動で選ばれている場合は、名前を確認するだけで大丈夫です。
3. 入力欄に変換したい音声をドラッグするか、ファイル選択ボタンで開きます。
4. **Pitch** は話し声や低めの仮歌なら `0`、高い仮歌を1オクターブ下げるなら `-12` にします。出力形式は **WAV** を選びます。
5. 変換開始ボタンを一度押し、処理が終わるまで待ちます。結果の再生ボタンで聴いて、ダウンロードボタンから保存します。

**声が変わっていれば成功です。** 同じ設定でフル尺のボーカルを変換できます。歌い方の追加調整が不要なら、第2章の準備は不要です。

[画像付きの公式変換ガイド（英語）](https://docs.applio.org/getting-started/inference/)

### ⑥ 曲に合わせる

伴奏入りの曲は、Applioの **Audio Separator** で歌声と伴奏に分けます。歌声（Vocals）だけを⑤で変換し、伴奏（Instrumental）は取っておきます。歌詞やMIDIしかない場合は、歌声合成ソフトなどで先に仮歌を作ってください。

音声編集ソフトで変換後の歌声と伴奏を別々のトラックに置き、先頭をそろえます。元の歌声をミュートして再生し、音量を調整して書き出します。歌声を1オクターブ下げた場合も、伴奏はそのまま使えます。

### 音質を調整したいときの目安

| 設定                                                   | おすすめの値 |
| ------------------------------------------------------ | ------------ |
| F0 Method（音程の検出）                                | RMVPE        |
| Embedder（声の特徴の抽出）                             | ContentVec   |
| Index Rate                                             | 0.2          |
| Protect                                                | 0.25         |
| Volume Envelope                                        | 0.15         |
| Speaker ID                                             | 0            |
| Autotune / Proposed Pitch / Formant Shifting / Cleanup | すべてオフ   |

アプリはモデルごとに設定を記憶することがあります。別のモデルから切り替えたら、特にPitchとIndexを確認してください。

## 2. 歌い方やブレスを調整する（オプション）

同梱ツールは第1章のアプリとは別に動きます。歌い出しや語尾を少し崩したり、サ行の音や息継ぎを本人の録音から加えたりできます。声の変換も同時に行うので、入力には**変換する前のボーカル**を使ってください。

<details>
<summary>Windows・Macの準備手順と起動方法を表示</summary>

### ① ツール用のApplioを用意する

このツールには、パソコン上で直接動かせるApplioのプログラム一式が必要です。第1章のアプリをインストールした方も、ツールを初めて使うときは以下の準備を行ってください。

1. **[歌い方変換ツール用のApplioをZIPでダウンロード](https://github.com/IAHispano/Applio/archive/a8e5ad43c4c47f6251b696740bb4c1e64410a65d.zip)** を押します。このツールで動作確認したバージョンです。
2. ダウンロードした `Applio-a8e5ad…zip` を第1章と同じ方法で展開します。
3. 展開したフォルダの中を開き、`core.py`、`requirements-engine.txt`、`rvc` が並んでいる場所を探します。二重にフォルダができている場合は、内側のフォルダを使います。
4. この3つが直接入っているフォルダの名前を `Applio` に変更します。元の配布フォルダ `offzeroid_singer` の隣に置きます。

```text
作業フォルダ/
├── Applio/
│   ├── core.py
│   ├── rvc/
│   └── requirements-engine.txt
└── offzeroid_singer/
    ├── はじめに.html
    ├── README.md
    ├── offzeroid_singer.pth
    ├── offzeroid_singer.index
    ├── start_windows.bat
    ├── start_mac.command
    └── tool/
```

### ② 初回だけ必要なセットアップ

[uvの公式インストール手順](https://docs.astral.sh/uv/getting-started/installation/) を開き、自分のOSに合う方法でuvをインストールします。uvはPythonと変換用の部品を用意するツールです。インストール後はターミナルを開き直してください。

以下は、お使いのOSの手順だけを実行します。インターネットに接続したまま、1行ずつ貼り付け、Enterを押して処理が終わるまで待ちます。

**Windows（PowerShell）**

エクスプローラーで `core.py` が見えるフォルダを開きます。上部のアドレス欄に `powershell` と入力してEnterを押します。

```powershell
uv venv .venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r requirements-engine.txt
.\.venv\Scripts\python.exe core.py prerequisites --no-pretraineds-hifigan --models --no-exe
```

Applio付属のインストーラーで env を作成済みなら、上の最後の行の Python を `.\env\python.exe` に読み替えてください。

**Mac（ターミナル）**

「ターミナル」を起動し、`cd` と半角スペースを入力します。Finderから `Applio` フォルダをターミナルにドラッグし、Returnを押します。

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -r requirements-engine.txt
.venv/bin/python core.py prerequisites --no-pretraineds-hifigan --models --no-exe
```

ツールはApplioのRMVPEとContentVecを使用します。PCM WAVはそのまま読み込めます。FFmpegがあれば、一部の読み込めない形式を自動でWAVに変換します。Rubber Bandがあればタイミング調整に使い、なければ内蔵処理を使います。環境によって仕上がりに少し差が出ます。

### ③ 起動して保存する

- **Windows**　ボーカルWAVを `start_windows.bat` にドラッグ＆ドロップします。ダブルクリックした場合は音源のパスを入力します。Applioの場所を聞かれたら、core.py を含むフォルダのパスを入力してください。
- **macOS**　`start_mac.command` をダブルクリックし、ボーカルWAVを選びます。Applioの場所を聞かれたら、core.py を含むフォルダを選びます。実行権限がない場合は内容を確認し、展開した offzeroid_singer フォルダで `bash start_mac.command` を実行できます。

4項目を順に半角数字で入力します。空欄でEnterを押すと初期値になります。最後に表示される保存先を開いてください。

| 出力                               | 内容                                                           |
| ---------------------------------- | -------------------------------------------------------------- |
| **output/曲名\_日時/Original.wav** | 伴奏に合わせる最終ボーカル                                     |
| pitch.wav                          | 声質と音程を変換した段階。リズム、子音、息を追加する前の確認用 |
| input.wav                          | 読み込み用のモノラル音源                                       |

音声編集ソフトで伴奏と Original.wav の先頭をそろえ、元の歌声をミュートします。歌声を1オクターブ下げた場合も伴奏は元のまま使えます。

</details>

## 3. 調整例

| 入力順       | 初期値 | 効果                                                             |
| ------------ | -----: | ---------------------------------------------------------------- |
| ① 移調       |    -12 | -24〜24の整数。0で元の高さ、-12で1オクターブ下                   |
| ② 崩し方     |   0.45 | 0〜1.5。歌い出し、語尾、持続音の揺れ、リズムと強弱をまとめて調整 |
| ③ サ行・シ音 |    0.7 | 0〜1。サ行や語尾の「スー」に本人の子音を混ぜる量                 |
| ④ 息継ぎ     |   0.65 | 0〜1.5。フレーズの直前に追加する息の音量                         |

| 使い分け             | 移調 | 崩し方 | サ行・シ音 | 息継ぎ |
| -------------------- | ---: | -----: | ---------: | -----: |
| 控えめな歌い回し     |  -12 |   0.45 |        0.7 |   0.65 |
| 子音と息だけ追加     |  -12 |      0 |        0.7 |   0.65 |
| カラオケの癖を強める |  -12 |      1 |        0.8 |    0.8 |
| 低い声の曲           |    0 |   0.35 |        0.6 |    0.5 |

崩し方、サ行・シ音、息継ぎは個別に0でオフにできます。元の仮歌に含まれる息や音程の揺れは残ります。子音は音の特徴から推定するため、別の音に反応することがあります。息は歌の合間に十分な静けさがあるときだけ追加します。

## 4. 困ったとき

| 症状                                  | 対処                                                                     |
| ------------------------------------- | ------------------------------------------------------------------------ |
| Format not recognised                 | PCM WAVに書き出してから読み込みます。拡張子の変更だけでは変換されません  |
| Applio Python environment not found   | Applio直下の env または .venv とフォルダ構成を確認します                 |
| rmvpe.pt や ContentVec が見つからない | 初回準備の prerequisites を、ツールが使うApplio環境で実行します          |
| 間奏で声が出る                        | ボーカルに残った楽器音をミュートし、長さを変えずに再変換します           |
| 音程が飛ぶ                            | 崩し方を0にして確認し、ハモリを分離した主旋律だけで試します              |
| サ行が強すぎる                        | サ行・シ音を0.3程度に下げます。必要なら息継ぎも下げます                  |
| ブレスが入らない                      | 短い間や残響の多い場所では追加されません。音量を上げても回数は増えません |

## モデル情報と利用上の注意

モデル仕様はRVC v2、40 kHz、HiFi-GAN、1話者、230エポックです。

変換した音声を公開するときは、AIによる歌声変換だと分かる表記をおすすめします。使用する楽曲や音源の利用条件もご確認ください。

動作確認環境はApple Silicon搭載Mac、Python 3.12、上記のApplioです。Windows用起動ファイルも同梱しています。Windows実機では未検証です。
