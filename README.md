# AIエージェント設計支援システム

特定のディレクトリ内でAIエージェントの設計から実装まで体系的に支援するシステムです。

## 🎯 特徴

- **📁 プロジェクト管理**: 各AIエージェントプロジェクトを独立したディレクトリで管理
- **🎯 対話的設計**: ステップ式の対話型インターフェースで要件定義
- **📄 自動ドキュメント生成**: 設計仕様書とREADMEを自動生成
- **🔧 テンプレート生成**: 実装用のコードテンプレートを自動作成
- **📊 プロジェクト追跡**: 設計進捗と状況を管理
- **🤖 マルチエージェント**: 複数の専門エージェントによる支援

## 🚀 クイックスタート

### 方法1: デモ実行（推奨）
```bash
python3 demo.py
```
**選択肢1**: 3つのサンプルプロジェクト自動作成
**選択肢2**: 対話式でオリジナルプロジェクト作成

### 方法2: コマンドライン使用
```bash
# 実行権限を付与（初回のみ）
chmod +x agent-designer

# 新しいプロジェクト作成
./agent-designer create my-ai-agent

# 設計プロセス開始
./agent-designer design my-ai-agent

# プロジェクト一覧
./agent-designer list
```

### 方法3: Desktop版Claude連携
1. `claude-start.py` をDesktop版Claudeにアップロード
2. 「このファイルを実行してください」と入力
3. メニューから選択して操作

## 📁 生成されるプロジェクト構造

```
my-project/
├── README.md              # プロジェクト概要
├── requirements.txt       # Python依存関係
├── .gitignore            # Git除外設定
├── src/                  # ソースコード
│   └── agent.py          # メインエージェント実装
├── config/               # 設定ファイル
│   ├── project.json      # プロジェクト設定
│   └── agent_config.yaml # エージェント設定
├── docs/                 # ドキュメント
│   └── specification.md  # 設計仕様書
├── tests/                # テストコード
│   └── test_agent.py     # ユニットテスト
├── data/                 # データファイル
├── tools/                # ツール・ユーティリティ
└── templates/            # テンプレートファイル
```

## 🎯 設計プロセス

1. **基本情報**: プロジェクト名、目的、対象ユーザー、ドメイン
2. **タスク定義**: 主要機能と具体的な作業内容
3. **ツールと制約**: 使用ツール・API、制約条件
4. **学習・データ設計**: データソース、学習目標
5. **評価指標**: 成功指標、測定方法

## 🤖 マルチエージェントシステム

### 対応エージェント一覧

| エージェント | 専門分野 | 起動コマンド |
|------------|---------|-------------|
| 🤖 coding   | プログラミング学習・開発支援 | `coding起動` |
| 🎨 design   | UI/UXデザイン・ビジュアル設計 | `design起動` |
| 📈 business | ビジネス戦略・企画・分析 | `business起動` |
| ✍️ writing  | 創作・ライティング・編集 | `writing起動` |
| 🔬 research | 調査・分析・レポート作成 | `research起動` |
| 🎭 renpy    | RenPy・ゲーム開発支援 | `renpy起動` |
| 🎓 tutor    | 汎用学習・教育支援 | `tutor起動` |
| 🛠️ custom   | カスタムエージェント | `custom起動` |

### 起動方法
`ai_agent_startup.md` をClaude会話にアップロードするとマルチエージェントシステムが起動します。

## 💻 実装開始

プロジェクト作成後：

```bash
# プロジェクトディレクトリに移動
cd projects/my-project

# 依存関係インストール
pip install -r requirements.txt

# エージェント実行
python src/agent.py

# テスト実行
python -m pytest tests/
```

## 💡 応用例

### カスタマーサポートエージェント
```bash
./agent-designer create customer-support
# 目的: 顧客からの問い合わせに自動応答
# ツール: Slack API, 社内FAQ検索, チケット管理システム
```

### データ分析エージェント
```bash
./agent-designer create data-analyst
# 目的: データの自動分析とレポート生成
# ツール: Pandas, Matplotlib, データベースアクセス
```

### コード生成エージェント
```bash
./agent-designer create code-generator
# 目的: 要件からコードを自動生成
# ツール: OpenAI API, GitHub API, コードテンプレート
```

## 🔧 高度な使用方法

### ワークスペースの指定
```bash
# カスタムワークスペースを使用
./agent-designer create my-project --workspace /custom/path

# 環境変数での指定
export AI_AGENT_WORKSPACE="/my/agents"
./agent-designer list
```

### プロジェクト設定の編集
```bash
# 設定ファイルを直接編集
vi projects/my-chatbot/config/project.json

# 再設計プロセスの実行
./agent-designer design my-chatbot
```

## 🔍 トラブルシューティング

### 依存関係の問題
```bash
# 手動でのパッケージインストール
pip3 install pyyaml --user

# Python環境の確認
python3 --version
```

### プロジェクトが見つからない
```bash
# ワークスペースの確認
ls -la projects/

# 設定ファイルの確認
cat projects/*/config/project.json
```

### 実行権限の問題
```bash
chmod +x claude-start.py
chmod +x agent-designer
```

## 🤝 カスタマイズ

### テンプレートのカスタマイズ
`designer.py`内の以下のメソッドを編集：
- `_generate_agent_template()`: エージェントコードテンプレート
- `_generate_config_template()`: 設定ファイルテンプレート
- `_generate_test_template()`: テストコードテンプレート

### 設計ステップの追加
`interactive_design()`メソッドに新しいステップを追加できます。

## 📁 システム設定

**作業ディレクトリ**: `/Users/imactom/Library/Mobile Documents/com~apple~CloudDocs/ai_agent_designer`

### ファイル構成
- `designer.py` - メインシステムロジック
- `claude-start.py` - Desktop版Claude用起動スクリプト
- `agent-designer` - メインシステム実行ファイル
- `demo.py` - デモンストレーション
- `directory_checker.py` - ディレクトリ確認用
- `ai_agent_startup.md` - マルチエージェント起動プロンプト

## 📄 ライセンス

このシステムは設計支援ツールとして提供されています。生成されたコードとプロジェクトは自由に使用・修正・配布可能です。

---

🤖 **Happy AI Agent Development!**