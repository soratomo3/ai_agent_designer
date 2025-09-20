#!/usr/bin/env python3
"""
AIエージェント設計支援システム - デモンストレーション
自動化されたサンプルプロジェクト作成
"""
import sys
import os
from pathlib import Path

# デザイナーモジュールをインポート
sys.path.append(str(Path(__file__).parent))
from designer import AIAgentDesigner

def demo_create_sample_project():
    """サンプルプロジェクトを自動作成するデモ"""
    print("🎬 AIエージェント設計システム - デモンストレーション")
    print("=" * 60)
    
    # デザイナーインスタンスを作成
    designer = AIAgentDesigner("./demo_projects")
    
    # サンプルプロジェクト1: カスタマーサポートエージェント
    print("\n📋 デモプロジェクト1: カスタマーサポートエージェント")
    print("-" * 40)
    
    project_name = "customer-support-agent"
    if designer.create_project(project_name):
        # プロジェクト設定を自動で設定
        designer.project_config.update({
            "basic_info": {
                "purpose": "顧客からの問い合わせに24時間自動応答し、適切なサポートを提供する",
                "target_users": "顧客、サポートチーム、マネージャー",
                "domain": "カスタマーサービス"
            },
            "tasks": [
                "顧客の質問を理解し適切な回答を提供",
                "FAQ検索と関連情報の提示",
                "エスカレーションが必要な問題の判断",
                "顧客満足度調査の実施",
                "サポート履歴の記録と管理"
            ],
            "tools": [
                "Slack API",
                "社内ナレッジベース検索",
                "チケット管理システム",
                "顧客データベース",
                "メール送信システム"
            ],
            "constraints": [
                "個人情報保護の遵守",
                "応答時間5秒以内",
                "24時間稼働",
                "多言語対応（日本語・英語）",
                "エスカレーション基準の厳守"
            ],
            "learning": {
                "data_source": "過去の問い合わせ履歴、FAQ、製品マニュアル、サポートガイドライン",
                "learning_goals": "回答精度の向上、顧客満足度の向上、適切なエスカレーション判断"
            },
            "metrics": {
                "success_metrics": "正答率85%以上、顧客満足度4.2以上、エスカレーション適正率90%以上、平均応答時間3秒以内"
            },
            "status": "設計完了"
        })
        
        designer._save_config()
        designer.generate_documents()
        designer.generate_templates()
        print(f"✅ {project_name} の作成完了")
    
    # サンプルプロジェクト2: データ分析エージェント
    print("\n📊 デモプロジェクト2: データ分析エージェント")
    print("-" * 40)
    
    project_name2 = "data-analysis-agent"
    if designer.create_project(project_name2):
        designer.project_config.update({
            "basic_info": {
                "purpose": "大量のデータから価値のある洞察を自動的に抽出し、ビジネス判断を支援する",
                "target_users": "データアナリスト、マーケティングチーム、経営陣",
                "domain": "データサイエンス・ビジネスインテリジェンス"
            },
            "tasks": [
                "データの収集と前処理",
                "統計分析と機械学習モデルの適用",
                "視覚化とレポート生成",
                "異常値検出とアラート",
                "予測分析と推奨事項の提示"
            ],
            "tools": [
                "Pandas/NumPy",
                "Scikit-learn",
                "Matplotlib/Seaborn",
                "データベース接続",
                "Slack通知",
                "レポート生成ツール"
            ],
            "constraints": [
                "データプライバシーの保護",
                "処理時間30分以内",
                "メモリ使用量8GB以下",
                "結果の解釈可能性",
                "監査ログの保持"
            ],
            "learning": {
                "data_source": "売上データ、顧客行動データ、市場データ、過去の分析結果",
                "learning_goals": "予測精度の向上、異常検出能力の向上、業務に役立つ洞察の発見"
            },
            "metrics": {
                "success_metrics": "予測精度90%以上、レポート生成時間15分以内、異常検出率95%以上、ユーザー採用率80%以上"
            },
            "status": "設計完了"
        })
        
        designer._save_config()
        designer.generate_documents()
        designer.generate_templates()
        print(f"✅ {project_name2} の作成完了")
    
    # サンプルプロジェクト3: コード生成エージェント
    print("\n💻 デモプロジェクト3: コード生成エージェント")
    print("-" * 40)
    
    project_name3 = "code-generator-agent"
    if designer.create_project(project_name3):
        designer.project_config.update({
            "basic_info": {
                "purpose": "自然言語の要件からプログラムコードを自動生成し、開発効率を大幅に向上させる",
                "target_users": "ソフトウェア開発者、プロジェクトマネージャー、技術者",
                "domain": "ソフトウェア開発・プログラミング"
            },
            "tasks": [
                "要件の解析と理解",
                "適切なプログラミング言語とフレームワークの選択",
                "コード構造の設計",
                "実装コードの生成",
                "テストコードの自動生成",
                "ドキュメントの作成"
            ],
            "tools": [
                "OpenAI Codex",
                "GitHub API",
                "コードテンプレートライブラリ",
                "構文解析ツール",
                "テストフレームワーク",
                "バージョン管理システム"
            ],
            "constraints": [
                "セキュリティ脆弱性の回避",
                "コード品質の維持",
                "ライセンス準拠",
                "実行可能な形での出力",
                "保守性の確保"
            ],
            "learning": {
                "data_source": "オープンソースコード、プログラミングベストプラクティス、API仕様書",
                "learning_goals": "コード品質の向上、生成速度の向上、より複雑な要件への対応"
            },
            "metrics": {
                "success_metrics": "コンパイル成功率95%以上、機能実装精度90%以上、生成時間5分以内、開発効率50%向上"
            },
            "status": "設計完了"
        })
        
        designer._save_config()
        designer.generate_documents()
        designer.generate_templates()
        print(f"✅ {project_name3} の作成完了")
    
    # 結果の表示
    print("\n🎉 デモンストレーション完了！")
    print("=" * 60)
    print("作成されたプロジェクト:")
    designer.list_projects()
    
    print(f"\n📁 プロジェクト保存先: {designer.workspace_dir.absolute()}")
    print("\n🚀 次のステップ:")
    print("  1. 各プロジェクトディレクトリを確認")
    print("  2. 生成されたコードとドキュメントをレビュー")
    print("  3. 要件に応じてカスタマイズ")
    print("  4. 実装とテストの開始")

def interactive_demo():
    """対話式デモ"""
    print("\n🤖 対話式デモを開始しますか？ (y/n): ", end="")
    if input().lower() == 'y':
        designer = AIAgentDesigner("./interactive_demo")
        
        print("\n新しいプロジェクトを作成します...")
        project_name = input("プロジェクト名を入力してください: ")
        
        if designer.create_project(project_name):
            print(f"\n📋 {project_name} の設計を開始します")
            designer.interactive_design()

if __name__ == "__main__":
    print("AIエージェント設計支援システム - デモンストレーション")
    print("\n選択してください:")
    print("1. 自動サンプルプロジェクト作成")
    print("2. 対話式デモ")
    print("3. 終了")
    
    choice = input("\n選択 (1-3): ").strip()
    
    if choice == "1":
        demo_create_sample_project()
    elif choice == "2":
        interactive_demo()
    elif choice == "3":
        print("👋 デモを終了します")
    else:
        print("❌ 無効な選択です")
