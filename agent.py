from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
)
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI

from tools import calculate_budget, google_hotels, search_flights

load_dotenv()


def load_system_prompt(prompt_path: Path) -> str:
    """Load the system prompt from disk."""
    if not prompt_path.exists():
        raise FileNotFoundError(f"System prompt file not found: {prompt_path}")
    return prompt_path.read_text(encoding="utf-8").strip()


PROMPT_PATH = Path(__file__).with_name("system_prompt.txt")
SYSTEM_PROMPT = load_system_prompt(PROMPT_PATH)

TOOLS = [search_flights, google_hotels, calculate_budget]
LOG_PATH = Path(__file__).with_name("agent.log")
NO_FLIGHT_SIGNAL = "No flights found for the requested route or its reverse route."
NON_FLIGHT_TRANSPORT_KEYWORDS = (
    "train",
    "limousine",
    "bus",
    "coach",
    "taxi",
    "ferry",
    "tàu",
    "tàu hỏa",
    "xe limousine",
    "xe khách",
    "xe buýt",
)


def setup_logger() -> logging.Logger:
    """Configure a file logger for agent session and turn tracing."""
    logger = logging.getLogger("travelbuddy")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    file_handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


LOGGER = setup_logger()


def get_openai_api_key() -> str:
    """Return the OpenAI API key or raise a setup error with clear instructions."""
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY is missing. Add it to a .env file or set it in your shell "
            "before running this script."
        )
    return api_key


def build_app() -> Any:
    """Create and compile the LangGraph app after environment validation."""
    api_key = get_openai_api_key()

    # Deterministic model for reliable tool-use behavior in a lab setting.
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=api_key)
    llm_with_tools = llm.bind_tools(TOOLS)

    # Agent node: calls the model with the full conversation state.
    def agent_node(state: MessagesState) -> Dict[str, List[AIMessage]]:
        response = llm_with_tools.invoke(state["messages"])
        return {"messages": [response]}

    # Tool node: executes any tool calls emitted by the model.
    tools_node = ToolNode(TOOLS)

    # Build the LangGraph routing:
    # START -> agent_node
    # agent_node -> tools_node (if tool is requested) OR END
    # tools_node -> agent_node (continue reasoning with tool output)
    builder = StateGraph(MessagesState)
    builder.add_node("agent_node", agent_node)
    builder.add_node("tools_node", tools_node)

    builder.add_edge(START, "agent_node")
    builder.add_conditional_edges(
        "agent_node",
        tools_condition,
        {
            "tools": "tools_node",
            "__end__": END,
        },
    )
    builder.add_edge("tools_node", "agent_node")

    return builder.compile()


def run_agent_turn(app: Any, history: List[BaseMessage]) -> Optional[AIMessage]:
    """Execute one graph turn and return the final assistant message for this turn."""
    final_ai_message: Optional[AIMessage] = None
    seen_tool_calls: set[str] = set()
    no_flight_data_found = False

    events = app.stream(
        {"messages": history},
        stream_mode="values",
    )

    for event in events:
        messages = event.get("messages", [])
        if not messages:
            continue

        last_message = messages[-1]
        if isinstance(last_message, ToolMessage):
            tool_output = str(last_message.content)
            if NO_FLIGHT_SIGNAL in tool_output:
                no_flight_data_found = True

        if isinstance(last_message, AIMessage):
            if last_message.tool_calls:
                for call in last_message.tool_calls:
                    tool_name = str(call.get("name", "unknown"))
                    call_key = str(call.get("id") or f"{tool_name}:{call.get('args', {})}")
                    if call_key in seen_tool_calls:
                        continue

                    seen_tool_calls.add(call_key)
                    LOGGER.info("Tool call: %s", tool_name)
                    print(f"TravelBuddy [tool-call]: {tool_name}")
            elif last_message.content:
                final_ai_message = last_message

    if final_ai_message and no_flight_data_found:
        response_text = str(final_ai_message.content).casefold()
        if any(keyword in response_text for keyword in NON_FLIGHT_TRANSPORT_KEYWORDS):
            LOGGER.warning("Response guard: blocked non-flight transport suggestion.")
            final_ai_message = AIMessage(
                content=(
                    "### Flight Data Result\n\n"
                    "I checked the flight database and found no flights for this route.\n\n"
                    "- TravelBuddy currently supports flight data only.\n"
                    "- I cannot provide train, limousine, bus, coach, taxi, or ferry data.\n\n"
                    "Please provide another origin and destination for flight search."
                )
            )

    return final_ai_message


if __name__ == "__main__":
    try:
        app = build_app()
    except EnvironmentError as exc:
        LOGGER.error("Startup failed: %s", exc)
        print(f"TravelBuddy setup error: {exc}")
        print("Create a .env file with OPENAI_API_KEY=your_api_key, then run again.")
        raise SystemExit(1) from exc

    print("TravelBuddy is ready. Type 'exit' to quit.\n")
    LOGGER.info("TravelBuddy started.")
    conversation: List[BaseMessage] = [SystemMessage(content=SYSTEM_PROMPT)]

    while True:
        user_text = input("User: ").strip()
        if user_text.lower() in {"exit", "quit"}:
            LOGGER.info("Session ended by user.")
            print("TravelBuddy: Goodbye and safe travels!")
            break

        if not user_text:
            LOGGER.info("Empty user input received.")
            print("TravelBuddy: Please enter a travel question.")
            continue

        LOGGER.info("User: %s", user_text)
        conversation.append(HumanMessage(content=user_text))

        try:
            assistant_message = run_agent_turn(app, conversation)
        except Exception:
            LOGGER.exception("Agent turn failed.")
            print("TravelBuddy: An internal error occurred. Please try again.\n")
            continue

        if assistant_message and assistant_message.content:
            conversation.append(assistant_message)
            LOGGER.info("Assistant: %s", assistant_message.content)
            print(f"TravelBuddy: {assistant_message.content}\n")
        else:
            LOGGER.warning("No assistant response generated.")
            print("TravelBuddy: I could not generate a response. Please try again.\n")
