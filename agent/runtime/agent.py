"""
Main AI Agent.
"""

from ollama import chat

from agent.ai.context_builder import ContextBuilder
from agent.ai.prompt_builder import PromptBuilder
from agent.runtime.executor import ToolExecutor
from agent.runtime.planner import Planner
from agent.runtime.tool_registry import ToolRegistry

from agent.tools.compare_funds_tool import CompareFundsTool
from agent.tools.profile_fund_tool import ProfileFundTool
from agent.tools.search_fund_tool import SearchFundTool


class Agent:
    """
    Main orchestration layer for the AI assistant.
    """

    def __init__(self):

        self.registry = ToolRegistry()

        self.registry.load(
            [
                SearchFundTool(),
                CompareFundsTool(),
                ProfileFundTool(),     # <-- NEW
            ]
        )

        self.planner = Planner(
            self.registry,
        )

        self.executor = ToolExecutor(
            self.registry,
        )

        self.context_builder = ContextBuilder()

        self.prompt_builder = PromptBuilder()

    # ---------------------------------------------------------

    def run(
        self,
        question: str,
    ) -> str:

        tool_call = self.planner.plan(
            question,
        )

        if tool_call is None:

            return (
                "Sorry, I couldn't determine "
                "how to answer that request."
            )

        result = self.executor.execute(
            tool_call.tool,
            **tool_call.arguments,
        )

        if not result.success:

            return result.message

        context = self.context_builder.build(
            result,
        )

        prompt = self.prompt_builder.build(
            tool_name=tool_call.tool,
            question=question,
            context=context,
        )

        response = chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.message.content