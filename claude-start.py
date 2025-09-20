#!/usr/bin/env python3
"""
Desktop版Claude用 簡単起動スクリプト
このファイルをDesktop版Claudeにドラッグ&ドロップまたはアップロードして実行
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    print("🤖 AIエージェント設計支援システム - Desktop版Claude統合起動")
    print("=" * 60)
    
    # スクリプトの場所を特定
    script_dir = Path(__file__).parent
    designer_path = script_dir / "agent-designer"
    
    if not designer_path.exists():
        print("❌ agent-designerが見つかりません")
        return
    
    print("📋 使用可能なオプション:")
    print("1. 新しいプロジェクトを作成")
    print("2. プロジェクト一覧を表示")
    print("3. 既存プロジェクトの設計を開始")
    print("4. 対話式でプロジェクト作成")
    print()
    
    choice = input("選択してください (1-4): ").strip()
    
    if choice == "1":
        project_name = input("プロジェクト名を入力してください: ").strip()
        if project_name:
            subprocess.run([str(designer_path), "create", project_name])
    elif choice == "2":
        subprocess.run([str(designer_path), "list"])
    elif choice == "3":
        project_name = input("設計するプロジェクト名を入力してください: ").strip()
        if project_name:
            subprocess.run([str(designer_path), "design", project_name])
    elif choice == "4":
        subprocess.run([str(designer_path), "create"])
    else:
        print("❌ 無効な選択です")

if __name__ == "__main__":
    main()