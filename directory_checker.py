#!/usr/bin/env python3
"""
AI Agent Designer - ディレクトリー自動チェック・リダイレクト機能

このスクリプトは、作業が常にiCloud Drive上の正しいリポジトリーで
行われることを保証します。
"""

import os
import shutil
import sys
from pathlib import Path

# 正式リポジトリーパス
OFFICIAL_REPO = Path("/Users/imactom/Library/Mobile Documents/com~apple~CloudDocs/ai_agent_designer")

# 間違いやすい場所のリスト
WRONG_PATHS = [
    Path("/Users/imactom/mcp-server/python-mcp/ai_agent_designer"),
    Path("/Users/imactom/mcp-server/python-mcp"),
    Path("./ai_agent_designer"),
    Path(".")
]

def check_current_directory():
    """現在のディレクトリーが正しい場所かチェック"""
    current = Path.cwd()
    
    if str(current) == str(OFFICIAL_REPO):
        print("✅ 正しいディレクトリーで作業中: iCloud Drive/ai_agent_designer")
        return True
    else:
        print(f"⚠️ 間違ったディレクトリー: {current}")
        print(f"🎯 正しいディレクトリー: {OFFICIAL_REPO}")
        return False

def auto_fix_directory():
    """間違ったディレクトリーでの作業を自動修正"""
    current = Path.cwd()
    
    # 間違った場所で作業している場合
    if str(current) != str(OFFICIAL_REPO):
        print("🔄 自動修正を実行中...")
        
        # 作業を正しい場所にリダイレクト
        os.chdir(OFFICIAL_REPO)
        print(f"✅ 作業ディレクトリーを変更: {OFFICIAL_REPO}")
        
        return True
    
    return False

def sync_files_to_official_repo(source_path, filename):
    """間違った場所のファイルを正しい場所に同期"""
    try:
        source_file = Path(source_path) / filename
        target_file = OFFICIAL_REPO / filename
        
        if source_file.exists() and str(source_file.parent) != str(OFFICIAL_REPO):
            # ファイルをコピー
            shutil.copy2(source_file, target_file)
            print(f"✅ ファイル同期完了: {filename} → iCloud Drive")
            
            # 元ファイルを削除（オプション）
            confirm = input(f"間違った場所のファイル {source_file} を削除しますか？ (y/N): ")
            if confirm.lower() == 'y':
                source_file.unlink()
                print(f"🗑️ 削除完了: {source_file}")
                
    except Exception as e:
        print(f"❌ 同期エラー: {e}")

def enforce_official_repo():
    """正式リポジトリーでの作業を強制"""
    print("🚀 AI Agent Designer - ディレクトリーチェック開始")
    print("=" * 50)
    
    # 1. ディレクトリーチェック
    is_correct = check_current_directory()
    
    # 2. 必要に応じて自動修正
    if not is_correct:
        auto_fix_directory()
    
    # 3. 正式リポジトリーの存在確認
    if not OFFICIAL_REPO.exists():
        print(f"❌ 正式リポジトリーが見つかりません: {OFFICIAL_REPO}")
        sys.exit(1)
    
    print("✅ システムチェック完了 - iCloud Drive上での作業準備完了")
    print("=" * 50)

if __name__ == "__main__":
    enforce_official_repo()
