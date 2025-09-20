"""
my-ai-agent - テストコード
RenPyストーリー学習支援エージェントのテスト
"""
import pytest
import asyncio
import sys
from pathlib import Path

# テスト対象をインポート
sys.path.append(str(Path(__file__).parent.parent / "src"))
from agent import RenPyStoryLearningAgent

class TestRenPyStoryLearningAgent:
    """RenPyストーリー学習支援エージェントのテストクラス"""
    
    def setup_method(self):
        """テスト前の準備"""
        self.agent = RenPyStoryLearningAgent()
        
        # テスト用ユーザープロファイル
        self.test_profile = {
            'scenario_experience': 'beginner',
            'writing_level': 'intermediate',
            'current_project_phase': 'planning',
            'project_progress': 20,
            'learning_time': 3,
            'goals': ['create_first_vn', 'improve_writing']
        }
    
    def test_initialization(self):
        """初期化のテスト"""
        assert self.agent is not None
        assert hasattr(self.agent, 'config')
        assert hasattr(self.agent, 'tools')
        assert hasattr(self.agent, 'user_profile')
        
        # ツールの初期化確認
        assert 'renpy_docs' in self.agent.tools
        assert 'web_search' in self.agent.tools
        assert 'itch_api' in self.agent.tools
        assert 'github_api' in self.agent.tools
    
    def test_set_user_profile(self):
        """ユーザープロファイル設定のテスト"""
        self.agent.set_user_profile(self.test_profile)
        
        assert self.agent.user_profile['scenario_experience'] == 'beginner'
        assert self.agent.user_profile['writing_level'] == 'intermediate'
        assert self.agent.user_profile['current_project_phase'] == 'planning'
        assert self.agent.user_profile['learning_time'] == 3
        assert len(self.agent.user_profile['goals']) == 2
    
    @pytest.mark.asyncio
    async def test_generate_learning_plan(self):
        """学習プラン生成のテスト"""
        self.agent.set_user_profile(self.test_profile)
        
        request = "初心者向けのRenPy学習プランを作成してください"
        result = await self.agent.generate_learning_plan(request)
        
        assert result["status"] == "success"
        assert "learning_plan" in result
        
        plan = result["learning_plan"]
        assert "user_level" in plan
        assert "current_phase" in plan
        assert "recommended_content" in plan
        assert "estimated_time" in plan
        assert "next_steps" in plan
        assert "resources" in plan
        
        # 推奨コンテンツの確認
        assert len(plan["recommended_content"]) > 0
        for content in plan["recommended_content"]:
            assert "title" in content
            assert "description" in content
            assert "type" in content
            assert "duration" in content
    
    @pytest.mark.asyncio
    async def test_generate_learning_plan_different_phases(self):
        """異なるフェーズでの学習プラン生成テスト"""
        phases = ['planning', 'scripting', 'production', 'testing', 'release']
        
        for phase in phases:
            profile = self.test_profile.copy()
            profile['current_project_phase'] = phase
            self.agent.set_user_profile(profile)
            
            request = f"{phase}フェーズの学習プランを作成してください"
            result = await self.agent.generate_learning_plan(request)
            
            assert result["status"] == "success"
            assert result["learning_plan"]["current_phase"] == phase
            assert len(result["learning_plan"]["recommended_content"]) > 0
    
    def test_get_phase_specific_content(self):
        """フェーズ別コンテンツ取得のテスト"""
        # プランニングフェーズのコンテンツ
        planning_content = self.agent._get_phase_specific_content('planning')
        assert len(planning_content) > 0
        assert any('ストーリー企画' in item['title'] for item in planning_content)
        
        # スクリプティングフェーズのコンテンツ
        scripting_content = self.agent._get_phase_specific_content('scripting')
        assert len(scripting_content) > 0
        assert any('RenPy' in item['title'] for item in scripting_content)
        
        # 存在しないフェーズの場合はプランニングコンテンツを返す
        unknown_content = self.agent._get_phase_specific_content('unknown_phase')
        assert unknown_content == planning_content
    
    def test_adjust_content_for_level(self):
        """レベル別コンテンツ調整のテスト"""
        base_content = [
            {'title': 'Test Content', 'description': 'Test', 'duration': 2}
        ]
        
        # 初心者レベル
        beginner_content = self.agent._adjust_content_for_level(base_content.copy(), 'beginner')
        assert beginner_content[0]['detail_level'] == 'basic'
        assert beginner_content[0]['prerequisites'] == []
        
        # 中級者レベル
        intermediate_content = self.agent._adjust_content_for_level(base_content.copy(), 'intermediate')
        assert intermediate_content[0]['detail_level'] == 'practical'
        assert 'basic_renpy_knowledge' in intermediate_content[0]['prerequisites']
        
        # 上級者レベル
        advanced_content = self.agent._adjust_content_for_level(base_content.copy(), 'advanced')
        assert advanced_content[0]['detail_level'] == 'advanced'
        assert len(advanced_content[0]['prerequisites']) >= 2
    
    def test_calculate_learning_time(self):
        """学習時間計算のテスト"""
        self.agent.set_user_profile(self.test_profile)
        
        content = [
            {'duration': 3},
            {'duration': 2},
            {'duration': 4}
        ]
        
        # 合計9時間、1日3時間学習 = 3日
        days = self.agent._calculate_learning_time(content)
        assert days == 3
        
        # 学習時間を変更してテスト
        self.agent.user_profile['learning_time'] = 1
        days = self.agent._calculate_learning_time(content)
        assert days == 9
    
    def test_generate_next_steps(self):
        """次ステップ生成のテスト"""
        phases = ['planning', 'scripting', 'production', 'testing', 'release']
        
        for phase in phases:
            steps = self.agent._generate_next_steps(phase)
            assert len(steps) > 0
            assert all(isinstance(step, str) for step in steps)
    
    def test_get_relevant_resources(self):
        """関連リソース取得のテスト"""
        # プランニングフェーズのリソース
        planning_resources = self.agent._get_relevant_resources('planning')
        assert len(planning_resources) > 0
        
        for resource in planning_resources:
            assert 'type' in resource
            assert 'title' in resource
        
        # スクリプティングフェーズのリソース
        scripting_resources = self.agent._get_relevant_resources('scripting')
        assert len(scripting_resources) > 0
    
    @pytest.mark.asyncio
    async def test_analyze_progress(self):
        """進捗分析のテスト"""
        self.agent.set_user_profile(self.test_profile)
        
        test_data = {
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
        
        result = await self.agent.analyze_progress(test_data)
        
        assert result["status"] == "success"
        assert "analysis" in result
        assert "recommendations" in result
        
        analysis = result["analysis"]
        assert "scenario_quality" in analysis
        assert "technical_skills" in analysis
        assert "completion_rate" in analysis
        assert "areas_for_improvement" in analysis
        
        # 低いスコアの領域が改善対象に含まれているか確認
        improvement_areas = analysis["areas_for_improvement"]
        assert any('asset' in area for area in improvement_areas)  # asset_score = 0.4
        assert any('optimization' in area for area in improvement_areas)  # optimization_score = 0.3
    
    def test_evaluate_scenario_quality(self):
        """シナリオ品質評価のテスト"""
        test_data = {
            'character_score': 0.8,
            'plot_score': 0.7,
            'dialogue_score': 0.6,
            'engagement_score': 0.9
        }
        
        quality = self.agent._evaluate_scenario_quality(test_data)
        
        assert quality['character_development'] == 0.8
        assert quality['plot_consistency'] == 0.7
        assert quality['dialogue_quality'] == 0.6
        assert quality['overall_engagement'] == 0.9
    
    def test_evaluate_technical_skills(self):
        """技術スキル評価のテスト"""
        test_data = {
            'scripting_score': 0.7,
            'asset_score': 0.5,
            'ui_score': 0.6,
            'optimization_score': 0.4
        }
        
        skills = self.agent._evaluate_technical_skills(test_data)
        
        assert skills['renpy_scripting'] == 0.7
        assert skills['asset_integration'] == 0.5
        assert skills['ui_implementation'] == 0.6
        assert skills['optimization'] == 0.4
    
    def test_identify_improvement_areas(self):
        """改善領域特定のテスト"""
        test_data = {
            'character_score': 0.5,  # 低いスコア
            'plot_score': 0.8,       # 高いスコア
            'dialogue_score': 0.4,   # 低いスコア
            'scripting_score': 0.3,  # 低いスコア
            'asset_score': 0.7       # 高いスコア
        }
        
        areas = self.agent._identify_improvement_areas(test_data)
        
        # 低いスコアの項目が含まれているか確認
        assert any('character_development' in area for area in areas)
        assert any('dialogue_quality' in area for area in areas)
        assert any('renpy_scripting' in area for area in areas)
        
        # 高いスコアの項目は含まれていないか確認
        assert not any('plot_consistency' in area for area in areas)
        assert not any('asset_integration' in area for area in areas)
    
    def test_generate_recommendations(self):
        """改善提案生成のテスト"""
        progress_data = {
            'areas_for_improvement': [
                'scenario_character_development',
                'scenario_plot_consistency',
                'technical_renpy_scripting'
            ]
        }
        
        recommendations = self.agent._generate_recommendations(progress_data)
        
        assert len(recommendations) == 3
        assert any('キャラクター' in rec for rec in recommendations)
        assert any('プロット' in rec for rec in recommendations)
        assert any('RenPy' in rec for rec in recommendations)
    
    @pytest.mark.asyncio
    async def test_error_handling(self):
        """エラーハンドリングのテスト"""
        # 不正なプロファイルでのテスト
        invalid_profile = None
        
        try:
            self.agent.set_user_profile(invalid_profile)
        except Exception:
            # エラーが発生することを確認
            pass
        
        # 不正なデータでの進捗分析
        invalid_data = "invalid_data"
        result = await self.agent.analyze_progress(invalid_data)
        
        # エラーステータスが返されることを確認
        assert result["status"] == "error"
        assert "error" in result

# ベンチマークテスト（パフォーマンス確認用）
class TestPerformance:
    """パフォーマンステスト"""
    
    def setup_method(self):
        self.agent = RenPyStoryLearningAgent()
        self.test_profile = {
            'scenario_experience': 'intermediate',
            'current_project_phase': 'scripting',
            'learning_time': 2
        }
    
    @pytest.mark.asyncio
    async def test_learning_plan_generation_speed(self):
        """学習プラン生成速度のテスト"""
        import time
        
        self.agent.set_user_profile(self.test_profile)
        
        start_time = time.time()
        result = await self.agent.generate_learning_plan("テスト用リクエスト")
        end_time = time.time()
        
        # 1秒以内に完了することを確認
        assert (end_time - start_time) < 1.0
        assert result["status"] == "success"
    
    @pytest.mark.asyncio
    async def test_multiple_requests(self):
        """複数リクエスト処理のテスト"""
        self.agent.set_user_profile(self.test_profile)
        
        # 10個の同時リクエスト
        tasks = []
        for i in range(10):
            task = self.agent.generate_learning_plan(f"リクエスト{i}")
            tasks.append(task)
        
        results = await asyncio.gather(*tasks)
        
        # すべてのリクエストが成功することを確認
        assert len(results) == 10
        assert all(result["status"] == "success" for result in results)

if __name__ == "__main__":
    # 基本的なテストを実行
    pytest.main([__file__, "-v"])
