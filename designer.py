#!/usr/bin/env python3
"""
AIエージェント設計支援システム - ディレクトリベース実装版
"""
import os
import json
import yaml
from datetime import datetime
from pathlib import Path
import argparse

class AIAgentDesigner:
    def __init__(self, workspace_dir="./projects"):
        self.workspace_dir = Path(workspace_dir)
        self.workspace_dir.mkdir(exist_ok=True)
        self.current_project = None
        self.project_config = {}
    
    def create_project(self, project_name):
        """新しいプロジェクトを作成"""
        project_dir = self.workspace_dir / project_name
        if project_dir.exists():
            print(f"❌ プロジェクト '{project_name}' は既に存在します。")
            return False
        
        # プロジェクトディレクトリ構造を作成
        directories = [
            "src",
            "config", 
            "docs",
            "tests",
            "data",
            "tools",
            "templates"
        ]
        
        for dir_name in directories:
            (project_dir / dir_name).mkdir(parents=True, exist_ok=True)
        
        # 初期設定ファイルを作成
        self.current_project = project_dir
        self.project_config = {
            "project_name": project_name,
            "created_at": datetime.now().isoformat(),
            "version": "1.0.0",
            "status": "設計中",
            "basic_info": {},
            "tasks": [],
            "tools": [],
            "constraints": [],
            "learning": {},
            "metrics": {}
        }
        
        self._save_config()
        self._create_initial_files()
        
        print(f"✅ プロジェクト '{project_name}' を作成しました: {project_dir}")
        return True
    
    def load_project(self, project_name):
        """既存プロジェクトを読み込み"""
        project_dir = self.workspace_dir / project_name
        config_file = project_dir / "config" / "project.json"
        
        if not config_file.exists():
            print(f"❌ プロジェクト '{project_name}' が見つかりません。")
            return False
        
        with open(config_file, 'r', encoding='utf-8') as f:
            self.project_config = json.load(f)
        
        self.current_project = project_dir
        print(f"✅ プロジェクト '{project_name}' を読み込みました。")
        return True
    
    def list_projects(self):
        """プロジェクト一覧を表示"""
        projects = []
        for item in self.workspace_dir.iterdir():
            if item.is_dir() and (item / "config" / "project.json").exists():
                with open(item / "config" / "project.json", 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    projects.append({
                        "name": config["project_name"],
                        "status": config.get("status", "不明"),
                        "created": config.get("created_at", "不明")
                    })
        
        if not projects:
            print("📂 プロジェクトが見つかりません。")
            return
        
        print("\n📋 プロジェクト一覧:")
        for p in projects:
            print(f"  • {p['name']} [{p['status']}] - {p['created'][:10]}")
    
    def interactive_design(self):
        """対話的な設計プロセス"""
        if not self.current_project:
            print("❌ プロジェクトが選択されていません。")
            return
        
        print(f"\n🎯 '{self.project_config['project_name']}' の設計を開始します\n")
        
        # ステップ1: 基本情報
        self._step_basic_info()
        
        # ステップ2: タスク定義
        self._step_tasks()
        
        # ステップ3: ツールと制約
        self._step_tools_constraints()
        
        # ステップ4: 学習・データ
        self._step_learning()
        
        # ステップ5: 評価指標
        self._step_metrics()
        
        # 設計完了
        self._finalize_design()
    
    def _step_basic_info(self):
        """基本情報の入力"""
        print("📋 ステップ1: 基本情報")
        
        purpose = input("目的・用途を入力してください: ")
        target_users = input("対象ユーザーを入力してください: ")
        domain = input("ドメイン（業界・分野）を入力してください: ")
        
        self.project_config["basic_info"] = {
            "purpose": purpose,
            "target_users": target_users,
            "domain": domain
        }
        
        self._save_config()
        print("✅ 基本情報を保存しました。\n")
    
    def _step_tasks(self):
        """タスク定義"""
        print("🎯 ステップ2: タスク定義")
        print("主要タスクを入力してください（空行で終了）:")
        
        tasks = []
        while True:
            task = input("タスク: ").strip()
            if not task:
                break
            tasks.append(task)
        
        self.project_config["tasks"] = tasks
        self._save_config()
        print(f"✅ {len(tasks)}個のタスクを保存しました。\n")
    
    def _step_tools_constraints(self):
        """ツールと制約の設定"""
        print("🔧 ステップ3: ツールと制約")
        
        # ツール
        print("使用ツールを入力してください（空行で終了）:")
        tools = []
        while True:
            tool = input("ツール: ").strip()
            if not tool:
                break
            tools.append(tool)
        
        # 制約
        print("制約条件を入力してください（空行で終了）:")
        constraints = []
        while True:
            constraint = input("制約: ").strip()
            if not constraint:
                break
            constraints.append(constraint)
        
        self.project_config["tools"] = tools
        self.project_config["constraints"] = constraints
        self._save_config()
        print(f"✅ ツール{len(tools)}個、制約{len(constraints)}個を保存しました。\n")
    
    def _step_learning(self):
        """学習・データ設計"""
        print("📚 ステップ4: 学習・データ設計")
        
        data_source = input("データソースを入力してください: ")
        learning_goals = input("学習目標を入力してください: ")
        
        self.project_config["learning"] = {
            "data_source": data_source,
            "learning_goals": learning_goals
        }
        
        self._save_config()
        print("✅ 学習設定を保存しました。\n")
    
    def _step_metrics(self):
        """評価指標の設定"""
        print("📊 ステップ5: 評価指標")
        
        success_metrics = input("成功指標を入力してください: ")
        
        self.project_config["metrics"] = {
            "success_metrics": success_metrics
        }
        
        self._save_config()
        print("✅ 評価指標を保存しました。\n")
    
    def _finalize_design(self):
        """設計完了処理"""
        self.project_config["status"] = "設計完了"
        self.project_config["completed_at"] = datetime.now().isoformat()
        self._save_config()
        
        # 設計書生成
        self.generate_documents()
        
        # 実装テンプレート生成
        self.generate_templates()
        
        print("🎉 設計が完了しました！")
        print(f"📁 プロジェクトディレクトリ: {self.current_project}")
    
    def generate_documents(self):
        """設計書を生成"""
        if not self.current_project:
            return
        
        # 設計仕様書
        spec_content = self._generate_specification()
        spec_file = self.current_project / "docs" / "specification.md"
        with open(spec_file, 'w', encoding='utf-8') as f:
            f.write(spec_content)
        
        # README生成
        readme_content = self._generate_readme()
        readme_file = self.current_project / "README.md"
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        print("📄 設計書を生成しました。")
    
    def generate_templates(self):
        """実装テンプレートを生成"""
        if not self.current_project:
            return
        
        # メインエージェントのテンプレート
        agent_template = self._generate_agent_template()
        agent_file = self.current_project / "src" / "agent.py"
        with open(agent_file, 'w', encoding='utf-8') as f:
            f.write(agent_template)
        
        # 設定ファイルテンプレート
        config_template = self._generate_config_template()
        config_file = self.current_project / "config" / "agent_config.yaml"
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(config_template)
        
        # テストテンプレート
        test_template = self._generate_test_template()
        test_file = self.current_project / "tests" / "test_agent.py"
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_template)
        
        print("🔧 実装テンプレートを生成しました。")
    
    def _generate_specification(self):
        """設計仕様書の内容を生成"""
        config = self.project_config
        basic = config.get("basic_info", {})
        
        return f"""# {config['project_name']} - 設計仕様書

## プロジェクト概要
**プロジェクト名**: {config['project_name']}
**目的**: {basic.get('purpose', '未設定')}
**対象ユーザー**: {basic.get('target_users', '未設定')}
**ドメイン**: {basic.get('domain', '未設定')}
**作成日**: {config.get('created_at', '不明')[:10]}

## 機能要件
### 主要タスク
{chr(10).join([f"- {task}" for task in config.get('tasks', [])])}

## 技術要件
### 使用ツール
{chr(10).join([f"- {tool}" for tool in config.get('tools', [])])}

### 制約条件
{chr(10).join([f"- {constraint}" for constraint in config.get('constraints', [])])}

## 学習・データ設計
**データソース**: {config.get('learning', {}).get('data_source', '未設定')}
**学習目標**: {config.get('learning', {}).get('learning_goals', '未設定')}

## 評価指標
{config.get('metrics', {}).get('success_metrics', '未設定')}

## 実装推奨事項
- MVP（最小機能製品）から開始
- 段階的な機能追加
- 継続的なフィードバック収集
- 定期的な性能評価

---
*生成日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    def _generate_readme(self):
        """README.mdの内容を生成"""
        config = self.project_config
        
        return f"""# {config['project_name']}

{config.get('basic_info', {}).get('purpose', 'AIエージェントプロジェクト')}

## プロジェクト構造
```
{config['project_name']}/
├── src/           # ソースコード
├── config/        # 設定ファイル
├── docs/          # ドキュメント
├── tests/         # テストコード
├── data/          # データファイル
├── tools/         # ツール・ユーティリティ
└── templates/     # テンプレートファイル
```

## セットアップ
1. 依存関係のインストール
2. 設定ファイルの編集
3. データの準備
4. エージェントの起動

## 使用方法
詳細は `docs/specification.md` を参照してください。

## 開発状況
- 状態: {config.get('status', '不明')}
- 作成日: {config.get('created_at', '不明')[:10]}

"""
    
    def _generate_agent_template(self):
        """AIエージェントのテンプレートコード"""
        config = self.project_config
        
        return f'''"""
{config['project_name']} - AIエージェント実装
自動生成されたテンプレートファイル
"""
import os
import yaml
from datetime import datetime
from pathlib import Path

class {config['project_name'].replace(' ', '').replace('-', '')}Agent:
    """
    {config.get('basic_info', {}).get('purpose', 'AIエージェント')}
    """
    
    def __init__(self, config_path="config/agent_config.yaml"):
        self.config_path = Path(config_path)
        self.config = self._load_config()
        self.tools = {{}}
        self._initialize()
    
    def _load_config(self):
        """設定ファイルを読み込み"""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return {{}}
    
    def _initialize(self):
        """エージェントの初期化"""
        print(f"🤖 {{self.__class__.__name__}} を初期化中...")
        self._setup_tools()
        print("✅ 初期化完了")
    
    def _setup_tools(self):
        """ツールのセットアップ"""
        # TODO: 必要なツールを初期化
{chr(10).join([f"        # {tool}" for tool in config.get('tools', [])])}
        pass
    
    async def process_request(self, request):
        """リクエストを処理"""
        try:
            # TODO: リクエスト処理のロジックを実装
{chr(10).join([f"            # {task}" for task in config.get('tasks', [])])}
            
            result = {{
                "status": "success",
                "response": "処理完了",
                "timestamp": datetime.now().isoformat()
            }}
            
            return result
            
        except Exception as e:
            return {{
                "status": "error",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }}
    
    def run(self):
        """エージェントを実行"""
        print(f"🚀 {{self.__class__.__name__}} を開始します")
        # TODO: メインループの実装

if __name__ == "__main__":
    agent = {config['project_name'].replace(' ', '').replace('-', '')}Agent()
    agent.run()
'''
    
    def _generate_config_template(self):
        """設定ファイルテンプレート"""
        config = self.project_config
        
        config_data = {
            "agent": {
                "name": config['project_name'],
                "version": config.get('version', '1.0.0'),
                "description": config.get('basic_info', {}).get('purpose', '')
            },
            "tools": config.get('tools', []),
            "constraints": config.get('constraints', []),
            "learning": config.get('learning', {}),
            "metrics": config.get('metrics', {})
        }
        
        return yaml.dump(config_data, default_flow_style=False, allow_unicode=True)
    
    def _generate_test_template(self):
        """テストテンプレート"""
        config = self.project_config
        class_name = config['project_name'].replace(' ', '').replace('-', '')
        
        return f'''"""
{config['project_name']} - テストコード
"""
import pytest
import sys
from pathlib import Path

# テスト対象をインポート
sys.path.append(str(Path(__file__).parent.parent / "src"))
from agent import {class_name}Agent

class Test{class_name}Agent:
    """AIエージェントのテストクラス"""
    
    def setup_method(self):
        """テスト前の準備"""
        self.agent = {class_name}Agent()
    
    def test_initialization(self):
        """初期化のテスト"""
        assert self.agent is not None
        assert hasattr(self.agent, 'config')
    
    @pytest.mark.asyncio
    async def test_process_request(self):
        """リクエスト処理のテスト"""
        request = "テスト用リクエスト"
        result = await self.agent.process_request(request)
        
        assert "status" in result
        assert "timestamp" in result
    
    # TODO: 追加のテストケースを実装
{chr(10).join([f"    # test_{task.replace(' ', '_').lower()}" for task in config.get('tasks', [])])}

if __name__ == "__main__":
    pytest.main([__file__])
'''
    
    def _save_config(self):
        """設定を保存"""
        if self.current_project:
            config_file = self.current_project / "config" / "project.json"
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(self.project_config, f, ensure_ascii=False, indent=2)
    
    def _create_initial_files(self):
        """初期ファイルを作成"""
        # .gitignore
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Project specific
data/sensitive/
config/secrets.yaml
"""
        gitignore_file = self.current_project / ".gitignore"
        with open(gitignore_file, 'w', encoding='utf-8') as f:
            f.write(gitignore_content)
        
        # requirements.txt
        requirements_content = """# AIエージェント開発用依存関係
openai>=1.0.0
anthropic>=0.7.0
pydantic>=2.0.0
pyyaml>=6.0
requests>=2.28.0
pytest>=7.0.0
pytest-asyncio>=0.21.0
"""
        req_file = self.current_project / "requirements.txt"
        with open(req_file, 'w', encoding='utf-8') as f:
            f.write(requirements_content)

def main():
    parser = argparse.ArgumentParser(description="AIエージェント設計支援システム")
    parser.add_argument("command", choices=["create", "load", "list", "design"], 
                       help="実行するコマンド")
    parser.add_argument("--project", "-p", help="プロジェクト名")
    parser.add_argument("--workspace", "-w", default="./projects", 
                       help="ワークスペースディレクトリ")
    
    args = parser.parse_args()
    
    designer = AIAgentDesigner(args.workspace)
    
    if args.command == "create":
        if not args.project:
            project_name = input("プロジェクト名を入力してください: ")
        else:
            project_name = args.project
        designer.create_project(project_name)
    
    elif args.command == "load":
        if not args.project:
            project_name = input("プロジェクト名を入力してください: ")
        else:
            project_name = args.project
        designer.load_project(project_name)
    
    elif args.command == "list":
        designer.list_projects()
    
    elif args.command == "design":
        if not args.project:
            designer.list_projects()
            project_name = input("設計するプロジェクト名を入力してください: ")
            designer.load_project(project_name)
        else:
            designer.load_project(args.project)
        
        designer.interactive_design()

if __name__ == "__main__":
    main()
