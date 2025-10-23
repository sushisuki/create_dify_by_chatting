"""
LLM Interface for analyzing user requirements
"""
import os
import json
from typing import Dict, Any, Optional
from openai import OpenAI


class LLMAnalyzer:
    """Analyze user requirements using LLM"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize LLM Analyzer

        Args:
            api_key: OpenAI API key (if None, will use OPENAI_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def analyze_requirements(self, user_input: str) -> Dict[str, Any]:
        """
        Analyze user requirements and extract parameters

        Args:
            user_input: User's natural language description

        Returns:
            Dictionary of extracted parameters
        """
        if not self.client:
            # Fallback: simple extraction without LLM
            return self._simple_extraction(user_input)

        system_prompt = """あなたはDifyアプリの設定を抽出するアシスタントです。
ユーザーの要望から以下のパラメータをJSON形式で抽出してください:

- app_name: アプリケーション名
- app_description: アプリケーションの説明
- system_prompt: AIへのシステムプロンプト（役割や振る舞いの指示）
- opening_statement: 最初の挨拶メッセージ
- suggested_questions: 提案する質問（配列形式）
- temperature: 応答の多様性（0.0-1.0、デフォルト0.7）
- retriever_enabled: ナレッジベース検索の有効化（true/false）

必ずJSON形式で返してください。"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )

            result = json.loads(response.choices[0].message.content)

            # Format suggested_questions for YML template
            if "suggested_questions" in result and isinstance(result["suggested_questions"], list):
                questions_yml = "\n".join([f"    - {q}" for q in result["suggested_questions"]])
                result["suggested_questions"] = questions_yml

            # Convert retriever_enabled to string
            if "retriever_enabled" in result:
                result["retriever_enabled"] = str(result["retriever_enabled"]).lower()

            return result

        except Exception as e:
            print(f"LLM analysis error: {e}")
            return self._simple_extraction(user_input)

    def _simple_extraction(self, user_input: str) -> Dict[str, Any]:
        """
        Simple fallback extraction without LLM

        Args:
            user_input: User input text

        Returns:
            Basic extracted parameters
        """
        params = {
            "app_name": "Custom Chatbot",
            "app_description": user_input[:100],  # First 100 chars as description
            "system_prompt": "You are a helpful assistant.",
        }

        # Check for knowledge/retrieval keywords
        knowledge_keywords = ["ナレッジ", "知識", "検索", "knowledge", "retrieval", "FAQ"]
        if any(keyword in user_input for keyword in knowledge_keywords):
            params["retriever_enabled"] = "true"

        return params
