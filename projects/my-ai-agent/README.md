# RenPy Story Learning Agent

🎭 **RenPyストーリー学習支援エージェント** - ビジュアルノベル開発の個人化された学習プラン提案システム

## 📋 プロジェクト概要

このAIエージェントは、RenPyでビジュアルノベルを開発している方々に向けて、開発フェーズに応じた個人化された学習プランを提案します。ストーリー・スクリプト重視のアプローチで、効果的な学習体験を提供します。

### 🎯 主な特徴

- **📚 フェーズ別学習**: 企画→実装→テスト→リリースの各段階に最適化された学習内容
- **📖 ストーリー重視**: シナリオ執筆とキャラクター開発に特化した指導
- **🎮 実践的アプローチ**: RenPy実装と組み合わせた実用的な学習プラン
- **📊 進捗分析**: 学習効果とプロジェクト品質の継続的な評価
- **⚖️ バランス型評価**: 技術スキル・学習継続性・作品品質を総合評価

## 🏗️ プロジェクト構造

```
my-ai-agent/
├── src/                    # ソースコード
│   └── agent.py           # メインエージェント実装
├── config/                # 設定ファイル
│   ├── project.json       # プロジェクト設定
│   └── agent_config.yaml  # エージェント設定
├── docs/                  # ドキュメント
│   └── specification.md   # 設計仕様書
├── tests/                 # テストコード
│   └── test_agent.py      # ユニットテスト
├── data/                  # データファイル
├── tools/                 # ツール・ユーティリティ
├── templates/             # テンプレートファイル
├── requirements.txt       # Python依存関係
├── .gitignore            # Git除外設定
└── README.md             # このファイル
```

## 🚀 セットアップ

### 1. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 2. 設定ファイルの確認

`config/agent_config.yaml` の内容を確認し、必要に応じて調整してください。

### 3. エージェントの起動

```bash
cd src
python agent.py
```

## 💻 使用方法

### 基本的な使用例

```python
from agent import RenPyStoryLearningAgent

# エージェントを初期化
agent = RenPyStoryLearningAgent()

# ユーザープロファイルを設定
user_profile = {
    'scenario_experience': 'beginner',  # beginner/intermediate/advanced
    'writing_level': 'intermediate',
    'current_project_phase': 'planning',  # planning/scripting/production/testing/release
    'project_progress': 20,  # 進捗率（%）
    'learning_time': 3,  # 1日の学習時間（時間）
    'goals': ['create_first_vn', 'improve_writing']
}

agent.set_user_profile(user_profile)

# 学習プランを生成
import asyncio
async def main():
    result = await agent.generate_learning_plan("初心者向けのRenPy学習プランをお願いします")
    print(result)

asyncio.run(main())
```

### 進捗分析

```python
# プロジェクトの進捗データを準備
progress_data = {
    'character_score': 0.7,
    'plot_score': 0.6,
    'dialogue_score': 0.5,
    'engagement_score': 0.8,
    'scripting_score': 0.6,
    'asset_score': 0.4,
    'ui_score': 0.5,
    'optimization_score': 0.3,
    'completion_rate': 45
}

# 進捗を分析
async def analyze():
    analysis = await agent.analyze_progress(progress_data)
    print("分析結果:", analysis)

asyncio.run(analyze())
```

## 🎭 開発フェーズについて

エージェントは以下の5つのフェーズに対応しています：

### 📖 Planning（企画・シナリオ作成）
- ストーリー企画の基礎
- キャラクター設定
- 世界観構築
- RenPy基本理解

### 💻 Scripting（スクリプト実装）
- RenPyスクリプト構文習得
- 対話システム実装
- 基本的なUI作成
- シーン遷移管理

### 🎨 Production（制作・統合）
- アセット統合
- 音響効果実装
- 視覚効果追加
- パフォーマンス最適化

### 🧪 Testing（テスト・デバッグ）
- バグ検出・修正
- プレイテスト実行
- ユーザビリティ改善
- 品質保証

### 🚀 Release（配布・マーケティング）
- パッケージング
- 配布プラットフォーム対応
- 宣伝材料作成
- コミュニティ対応

## 🔧 開発・カスタマイズ

### テストの実行

```bash
cd tests
python -m pytest test_agent.py -v
```

### 設定のカスタマイズ

`config/agent_config.yaml` で以下の設定を調整できます：

- **学習フェーズの期間**: 各フェーズの推定期間
- **ユーザーレベル設定**: 初心者〜上級者の特性定義
- **評価指標の重み**: シナリオ・継続性・品質の重要度
- **API設定**: 外部リソースへのアクセス設定

### 機能拡張

新しい学習内容や評価指標を追加する場合：

1. `src/agent.py` の該当メソッドを編集
2. `config/agent_config.yaml` に新しい設定を追加
3. `tests/test_agent.py` にテストケースを追加

## 📊 評価指標

エージェントは以下の3つの指標でバランス良く評価します：

| 指標 | 重み | 説明 |
|------|------|------|
| **シナリオ執筆力** | 40% | 文字数、構成力、キャラクター開発スキルの向上 |
| **学習完了率・継続率** | 30% | エージェントの使いやすさと学習の継続性 |
| **完成作品の評価** | 30% | 最終的な作品品質とプレイヤーフィードバック |

## 🛠️ 使用技術・ツール

- **RenPy公式ドキュメント**: 体系的な学習リソース
- **Web検索**: 最新のRenPy関連情報
- **itch.io API**: ビジュアルノベル事例調査
- **GitHub API**: オープンソースプロジェクト参照

## 📚 参考リソース

- [RenPy公式サイト](https://www.renpy.org/)
- [RenPy Quickstart](https://www.renpy.org/doc/html/quickstart.html)
- [itch.io - Visual Novel Games](https://itch.io/games/tag-visual-novel)

## 🐛 トラブルシューティング

### よくある問題

**Q: エージェントが起動しない**
- `requirements.txt` の依存関係がインストールされているか確認
- Python 3.8以上が必要です

**Q: 学習プランが生成されない**
- ユーザープロファイルが正しく設定されているか確認
- `config/agent_config.yaml` の設定を確認

**Q: テストが失敗する**
- 仮想環境で必要なパッケージがインストールされているか確認
- `pytest-asyncio` パッケージが必要です

## 📄 ライセンス

このプロジェクトは教育・研究目的で作成されました。
生成されたコードとプロジェクトは自由に使用・修正・配布可能です。

## 🤝 コントリビューション

改善提案やバグレポートは歓迎します！

## 📞 サポート

質問や問題がある場合は、プロジェクトのIssueを作成してください。

---

**🎮 Happy RenPy Development! 🎭**

*最終更新: 2025-09-13*
