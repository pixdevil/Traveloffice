"""Core marketing agent powered by Claude API with tool use."""

import json
import anthropic

from marketing_agent.prompts import SYSTEM_PROMPT
from marketing_agent.tools import ALL_TOOLS
from marketing_agent.tools.campaign import CAMPAIGN_TOOL_HANDLERS
from marketing_agent.tools.copywriting import COPYWRITING_TOOL_HANDLERS
from marketing_agent.tools.seo import SEO_TOOL_HANDLERS
from marketing_agent.tools.reporting import REPORTING_TOOL_HANDLERS

# Merge all tool handlers into one dispatch table
TOOL_HANDLERS = {
    **CAMPAIGN_TOOL_HANDLERS,
    **COPYWRITING_TOOL_HANDLERS,
    **SEO_TOOL_HANDLERS,
    **REPORTING_TOOL_HANDLERS,
}

MODEL = "claude-opus-4-6"
MAX_TOKENS = 8192
MAX_TURNS = 20


class MarketingAgent:
    """Performance marketing agent that uses Claude with tool use."""

    def __init__(self, api_key: str | None = None):
        """Initialize the agent. Uses ANTHROPIC_API_KEY env var if no key provided."""
        if api_key:
            self.client = anthropic.Anthropic(api_key=api_key)
        else:
            self.client = anthropic.Anthropic()

        self.messages: list[dict] = []
        self.tools = ALL_TOOLS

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
                system=SYSTEM_PROMPT,
                tools=self.tools,
                thinking={"type": "adaptive"},
                messages=self.messages,
            )

            # If no tool use, we're done
            if response.stop_reason == "end_turn":
                self.messages.append({"role": "assistant", "content": response.content})
                # Extract text from response
                text_parts = []
                for block in response.content:
                    if block.type == "text":
                        text_parts.append(block.text)
                return "\n".join(text_parts)

            # Handle tool use
            tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
            if not tool_use_blocks:
                # No tool use and not end_turn — shouldn't happen, but handle gracefully
                self.messages.append({"role": "assistant", "content": response.content})
                text_parts = [b.text for b in response.content if b.type == "text"]
                return "\n".join(text_parts)

            # Append assistant message with tool_use blocks
            self.messages.append({"role": "assistant", "content": response.content})

            # Execute tools and collect results
            tool_results = []
            for tool_block in tool_use_blocks:
                print(f"  [Tool] {tool_block.name}({json.dumps(tool_block.input, indent=None)[:100]}...)")
                result = self._execute_tool(tool_block.name, tool_block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_block.id,
                    "content": result,
                })

            # Send results back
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
                system=SYSTEM_PROMPT,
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

            # Handle tool use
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
