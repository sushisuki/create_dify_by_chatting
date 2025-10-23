"""
Dify DSL Generator Core Module
"""
import os
import yaml
from pathlib import Path
from typing import Dict, Any


class DifyDSLGenerator:
    """Dify DSL YML file generator"""

    def __init__(self, template_dir: str = None):
        if template_dir is None:
            # Default to templates directory relative to project root
            project_root = Path(__file__).parent.parent
            template_dir = project_root / "templates"
        self.template_dir = Path(template_dir)

    def load_template(self, template_name: str = "chatbot_template.yml") -> str:
        """Load template file"""
        template_path = self.template_dir / template_name
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()

    def generate_chatbot_dsl(self, params: Dict[str, Any]) -> str:
        """
        Generate Chatbot DSL from parameters

        Args:
            params: Dictionary containing chatbot parameters

        Returns:
            Generated YML string
        """
        # Load template
        template = self.load_template("chatbot_template.yml")

        # Set default values
        defaults = {
            "app_name": "My Chatbot",
            "app_description": "AI-powered chatbot",
            "app_icon": "🤖",
            "app_icon_background": "#FFEAD5",
            "model_provider": "openai",
            "model_name": "gpt-3.5-turbo",
            "temperature": 0.7,
            "max_tokens": 1024,
            "system_prompt": "You are a helpful assistant.",
            "opening_statement": "こんにちは！何かお手伝いできることはありますか?",
            "suggested_questions": "    - どんなことができますか?\n    - 使い方を教えてください",
            "retriever_enabled": "false"
        }

        # Merge with provided params
        merged_params = {**defaults, **params}

        # Format template with parameters
        yml_content = template.format(**merged_params)

        return yml_content

    def save_dsl(self, yml_content: str, output_path: str) -> bool:
        """
        Save DSL to file

        Args:
            yml_content: YML content string
            output_path: Output file path

        Returns:
            True if successful
        """
        try:
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(yml_content)

            return True
        except Exception as e:
            print(f"Error saving DSL: {e}")
            return False

    def validate_yml(self, yml_content: str) -> bool:
        """
        Validate YML syntax

        Args:
            yml_content: YML content string

        Returns:
            True if valid
        """
        try:
            yaml.safe_load(yml_content)
            return True
        except yaml.YAMLError as e:
            print(f"YML validation error: {e}")
            return False
