"""
Employee — A configurable marketing agent for a specific customer and industry.

Each Employee is an AI marketing specialist configured with:
- An industry template (benchmarks, seasonality, audiences, copy rules)
- A customer profile (brand name, products, voice, goals, budget)
- Access to the shared marketing toolset
"""

import json
import anthropic

from agency.prompts import build_system_prompt
from agency.tools import ALL_TOOLS, TOOL_HANDLERS

MODEL = "claude-opus-4-6"
MAX_TOKENS = 8192
MAX_TURNS = 20


class Employee:
    """An AI marketing employee configured for a specific customer + industry."""

    def __init__(
        self,
        employee_id: str,
        customer: dict,
        industry: dict,
        api_key: str | None = None,
    ):
        """
        Create a new Employee.

        Args:
            employee_id: Unique identifier for this employee.
            customer: Customer profile dict with keys:
                - name (str): Company/brand name
                - products (list[str]): Products or services offered
                - audience (str): Primary target audience description
                - voice (str): Brand voice / tone
                - goals (list[str]): Marketing goals
                - budget (float): Monthly marketing budget
                - channels (list[str]): Active marketing channels
                - website (str, optional): Company website
            industry: Industry template dict (from agency.industries).
            api_key: Anthropic API key (or uses ANTHROPIC_API_KEY env var).
        """
        self.employee_id = employee_id
        self.customer = customer
        self.industry = industry
        self.messages: list[dict] = []
        self.tools = ALL_TOOLS

        self.system_prompt = build_system_prompt(customer, industry)

        if api_key:
            self.client = anthropic.Anthropic(api_key=api_key)
        else:
            self.client = anthropic.Anthropic()

    @property
    def display_name(self) -> str:
        return f"{self.customer['name']} Marketing Agent"

    @property
    def summary(self) -> dict:
        return {
            "employee_id": self.employee_id,
            "customer": self.customer["name"],
            "industry": self.industry["name"],
            "channels": self.customer.get("channels", []),
            "budget": self.customer.get("budget"),
            "goals": self.customer.get("goals", []),
        }

    def _execute_tool(self, name: str, input_data: dict) -> str:
        """Execute a tool by name and return the result."""
        handler = TOOL_HANDLERS.get(name)
        if handler is None:
            return json.dumps({"error": f"Unknown tool: {name}"})
        try:
            return handler(input_data)
        except Exception as e:
            return json.dumps({"error": f"Tool execution failed: {str(e)}"})

    def chat(self, user_message: str) -> str:
        """Send a message and get a response, handling tool use automatically."""
        self.messages.append({"role": "user", "content": user_message})

        turns = 0
        while turns < MAX_TURNS:
            turns += 1

            response = self.client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=self.system_prompt,
                tools=self.tools,
                thinking={"type": "adaptive"},
                messages=self.messages,
            )

            if response.stop_reason == "end_turn":
                self.messages.append({"role": "assistant", "content": response.content})
                text_parts = [b.text for b in response.content if b.type == "text"]
                return "\n".join(text_parts)

            tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
            if not tool_use_blocks:
                self.messages.append({"role": "assistant", "content": response.content})
                text_parts = [b.text for b in response.content if b.type == "text"]
                return "\n".join(text_parts)

            self.messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for tool_block in tool_use_blocks:
                result = self._execute_tool(tool_block.name, tool_block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_block.id,
                    "content": result,
                })

            self.messages.append({"role": "user", "content": tool_results})

        return "[Agent reached maximum turns. Please try a more specific request.]"

    def stream_chat(self, user_message: str):
        """Stream a response, yielding text chunks as they arrive."""
        self.messages.append({"role": "user", "content": user_message})

        turns = 0
        while turns < MAX_TURNS:
            turns += 1

            with self.client.messages.stream(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=self.system_prompt,
                tools=self.tools,
                thinking={"type": "adaptive"},
                messages=self.messages,
            ) as stream:
                for text in stream.text_stream:
                    yield text
                response = stream.get_final_message()

            if response.stop_reason == "end_turn":
                self.messages.append({"role": "assistant", "content": response.content})
                return

            tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
            if not tool_use_blocks:
                self.messages.append({"role": "assistant", "content": response.content})
                return

            self.messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for tool_block in tool_use_blocks:
                yield f"\n  [Using tool: {tool_block.name}]\n"
                result = self._execute_tool(tool_block.name, tool_block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_block.id,
                    "content": result,
                })

            self.messages.append({"role": "user", "content": tool_results})

    def reset(self):
        """Clear conversation history."""
        self.messages = []
