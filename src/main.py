#!/usr/bin/env python3
"""
Dify DSL Generator - Main CLI Interface
"""
import argparse
import sys
from pathlib import Path
from dotenv import load_dotenv

from dsl_generator import DifyDSLGenerator
from llm_interface import LLMAnalyzer


def main():
    """Main CLI entry point"""
    # Load environment variables
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Dify DSL YML Generator - 自然言語からDifyアプリを生成"
    )
    parser.add_argument(
        "description",
        nargs="?",
        help="アプリケーションの説明（対話モードの場合は省略可）"
    )
    parser.add_argument(
        "-o", "--output",
        default="../output/my_chatbot.yml",
        help="出力ファイルパス (デフォルト: ../output/my_chatbot.yml)"
    )
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="LLMを使用せず、シンプルな抽出のみ実行"
    )
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="対話モードで実行"
    )

    args = parser.parse_args()

    # Initialize components
    generator = DifyDSLGenerator()
    analyzer = LLMAnalyzer() if not args.no_llm else None

    # Get user input
    if args.interactive or not args.description:
        print("=" * 60)
        print("Dify DSL Generator - 対話モード")
        print("=" * 60)
        print("\n作成したいチャットボットについて説明してください:")
        print("(例: 社内FAQに答えるチャットボット。ナレッジベースを検索して回答します。)")
        print()
        user_input = input("> ")
    else:
        user_input = args.description

    if not user_input or not user_input.strip():
        print("エラー: 説明が入力されていません")
        sys.exit(1)

    print("\n📝 要件を分析中...")

    # Analyze requirements
    if analyzer:
        try:
            params = analyzer.analyze_requirements(user_input)
            print("✅ LLMによる分析完了")
        except Exception as e:
            print(f"⚠️ LLM分析エラー: {e}")
            print("⚠️ シンプルモードにフォールバック")
            params = LLMAnalyzer(api_key=None).analyze_requirements(user_input)
    else:
        params = LLMAnalyzer(api_key=None).analyze_requirements(user_input)
        print("✅ シンプル分析完了")

    print("\n抽出されたパラメータ:")
    print("-" * 60)
    for key, value in params.items():
        # Truncate long values for display
        display_value = str(value)[:100]
        if len(str(value)) > 100:
            display_value += "..."
        print(f"  {key}: {display_value}")
    print("-" * 60)

    # Generate DSL
    print("\n🔧 DSLを生成中...")
    yml_content = generator.generate_chatbot_dsl(params)

    # Validate
    if generator.validate_yml(yml_content):
        print("✅ YML検証成功")
    else:
        print("❌ YML検証失敗")
        sys.exit(1)

    # Save to file
    print(f"\n💾 ファイルに保存中: {args.output}")
    if generator.save_dsl(yml_content, args.output):
        print(f"✅ 保存完了: {args.output}")
        print("\n" + "=" * 60)
        print("🎉 Dify DSLファイルが正常に生成されました!")
        print("=" * 60)
        print(f"\n次のステップ:")
        print(f"1. Difyにログイン")
        print(f"2. スタジオで「DSLをインポート」を選択")
        print(f"3. {args.output} をアップロード")
        print("\nまたは、ファイル内容をプレビュー:")
        print(f"  cat {args.output}")
    else:
        print("❌ 保存失敗")
        sys.exit(1)


if __name__ == "__main__":
    main()
