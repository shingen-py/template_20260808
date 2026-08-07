# simple-agent-template-mvp-first

**はじめてのAIエージェント駆動開発テンプレート**

このテンプレートは、もくもく会の3時間で「1人の利用者が、1つのデータを使い、1つの操作を最後まで行えるMVP」を作るための出発点です。

付属アプリは、CSVの読み込みや検索が動くことを確認するためのサンプルです。**開発はサンプルの説明からではなく、AIと自分のMVPを決めるところから始めます。**

## 対応するAIエージェント

- Codexなど、`AGENTS.md`を利用するAIエージェント
- Claude Code（`CLAUDE.md`から共通ルールの`AGENTS.md`を読み込みます）

Claude Codeを使う場合は、このフォルダをターミナルで開いて起動します。

```text
claude
```

起動後は`PROMPTS.md`の「0. MVPを一緒に決める」から始めます。必要であれば、Claude Codeの`/memory`で`CLAUDE.md`が読み込まれていることを確認できます。

## 最初に理解しておくこと

- サンプル起動は「準備チェック」です
- サンプルの利用者や機能は、あなたが作るMVPではありません
- 最初のAIとの対話では、`PROJECT.md`を一緒に決めます
- `PROJECT.md`と`DATA.md`が決まってから、AIに`TASKS.md`の案を作らせます
- `TASKS.md`は、ZIPを開いただけでは自動生成されません

## 準備チェック（約5分）

### 1. フォルダを複製する

元のZIPは残し、このフォルダを自分のアプリ名へ複製します。

### 2. サンプルアプリを起動する

Windows（PowerShell）:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

macOS / Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

ブラウザが自動で開かない場合は、`http://localhost:8501`を開きます。

### 3. 動くことだけ確認する

次の3点を1回ずつ試します。

1. カテゴリまたはキーワードで候補を絞れる
2. 0件のとき案内が表示される
3. データの出所が表示される

ここでは機能を変更しません。起動できなければ、運営スタッフへ相談するか、`PROMPTS.md`の「A. 準備チェックで困ったとき」を使います。

## 開発のスタート：AIとMVPを決める

`PROMPTS.md`の「0. MVPを一緒に決める」を、AIエージェントへ貼り付けます。

AIは一度に1問ずつ質問します。質問に答えながら、次の6項目を決めます。

- 誰が使うか
- どんな場面で困っているか
- どのデータを使うか
- 利用者が行う1つの操作
- 操作後に何が分かれば成功か
- 3時間では作らないもの

AIが`PROJECT.md`の変更案を示したら、人間が内容を確認します。問題がなければ「この案を反映してください」と依頼します。

## 最初から完成までの手順

1. サンプルが起動することを短く確認する
2. AIの質問に答え、自分のMVPを決める
3. 内容を確認して`PROJECT.md`へ反映する
4. AIの質問に答え、使用データと`DATA.md`を決める
5. AIに`TASKS.md`の案を作らせ、人間が確認して反映する
6. `TASKS.md`の1タスクだけを`doing`にして実装する
7. 自動テストと人間の画面操作で確認する
8. READMEと1分デモを整える

依頼文はすべて`PROMPTS.md`にあります。迷ったら、上から順に使用してください。

## 完成の目安

- 対象にする利用者を1人に絞れている
- 使用するデータと出所を説明できる
- 主要な操作が1つ、最初から最後まで動く
- 0件やデータエラーのとき、次の行動が分かる
- 自動テストと人間の画面操作の両方で確認している
- 1分でデモできる

## ファイル案内

| ファイル | 役割 |
|---|---|
| `README.md` | 人間向けの入口。最初から完成までの手順 |
| `AGENTS.md` | AIエージェントが守る共通の作業ルール |
| `CLAUDE.md` | Claude Code向けの入口。`AGENTS.md`を読み込む |
| `PROJECT.md` | 誰の何を解決し、どこまで作れば完成か |
| `DATA.md` | データの出所、列の意味、利用上の注意 |
| `TASKS.md` | AIが提案し、人間が確定する作業一覧 |
| `PROMPTS.md` | 順番に使えるAIへの依頼文 |
| `app.py` | Web画面 |
| `data_utils.py` | CSVの読み込みと絞り込み処理 |
| `data/sample.csv` | 動作確認用の架空データ |
| `tests/` | データ処理の自動テスト |

## 動作確認

変更後は次を実行します。

```text
python -m unittest discover -s tests -v
python -m py_compile app.py data_utils.py
```

仮想環境を有効化していない場合は、`python`をWindowsでは`.venv\Scripts\python`、macOS / Linuxでは`.venv/bin/python`に置き換えてください。

自動テストの後に、画面でも主要な操作を1回確認します。テストが通ることと、利用者が使えることの両方が完成条件です。

## 大切なルール

- `data/sample.csv`は架空データです。公式オープンデータとして扱いません
- 実データの利用条件と出所は、人間が元サイトで確認します
- 個人情報、秘密情報、APIキーをファイルへ書きません
- 公開、課金、外部サービス接続、データ削除は、人間が確認してから行います
- 未完成の機能を増やすより、1つの操作を完成させます
