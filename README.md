# Dify DSL Generator

自然言語の説明から、Dify DSL形式のYMLファイルを自動生成するツール

## 概要

このツールは、ユーザーが自然言語でアプリケーションの要件を入力すると、Difyプラットフォームでインポート可能なDSL（Domain Specific Language）形式のYMLファイルを自動生成します。

**現在対応しているアプリタイプ:**
- Chatbot（チャットボット）

## 特徴

- 自然言語入力に対応
- OpenAI APIによるインテリジェントな要件解析（オプション）
- シンプルモード（LLMなし）でも動作
- 対話型CLI
- バリデーション機能付き

## セットアップ

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. 環境変数の設定（オプション）

OpenAI APIを使用する場合:

```bash
cp .env.example .env
# .envファイルを編集してOPENAI_API_KEYを設定
```

**注意:** APIキーがなくても、シンプルモードで動作します。

## 使い方

### 基本的な使い方（対話モード）

```bash
cd src
python main.py -i
```

プロンプトが表示されたら、作成したいアプリの説明を入力:

```
> 社内FAQに答えるチャットボット。ナレッジベースを検索して回答します。
```

### コマンドライン引数で指定

```bash
cd src
python main.py "カスタマーサポート用のチャットボット"
```

### オプション

```
  -i, --interactive     対話モードで実行
  -o, --output PATH     出力ファイルパス (デフォルト: output/my_chatbot.yml)
  --no-llm             LLMを使用せず、シンプルな抽出のみ実行
```

## 使用例

詳細な使用例は [examples/usage_examples.md](examples/usage_examples.md) を参照してください。

### 入力例

```
社内FAQ専用チャットボット。
ナレッジベースから関連情報を検索して、正確な回答を提供します。
営業時間、福利厚生、ITサポートなどの質問に対応。
```

### 出力

`output/my_chatbot.yml` にDify DSL形式のYMLファイルが生成されます。

## Difyへのインポート

1. Difyダッシュボードにアクセス
2. 「スタジオ」→「DSLをインポート」を選択
3. 生成されたYMLファイルをアップロード
4. インポート完了

## プロジェクト構造

```
create_dify_by_chatting/
├── README.md
├── requirements.txt
├── .env.example
├── src/
│   ├── main.py              # CLIエントリーポイント
│   ├── dsl_generator.py     # DSL生成コア
│   └── llm_interface.py     # LLM要件解析
├── templates/
│   └── chatbot_template.yml # Chatbotテンプレート
├── examples/
│   └── usage_examples.md    # 使用例
└── output/                  # 生成されたYMLファイル
```

## MVP機能（現在のバージョン）

- ✅ Chatbotテンプレート
- ✅ 基本的なDSL生成
- ✅ OpenAI APIによる要件解析
- ✅ シンプルモード（LLMなし）
- ✅ 対話型CLI
- ✅ YMLバリデーション

## 今後の拡張予定

- [ ] Workflow/Chatflowテンプレート
- [ ] Agentテンプレート
- [ ] WebUI
- [ ] カスタムノードの自動配置
- [ ] テンプレートライブラリの拡充

## ライセンス

MIT License

## 貢献

Issue、Pull Requestを歓迎します！
