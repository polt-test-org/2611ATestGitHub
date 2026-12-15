"""Integration tests for the Hello World agent."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest


@pytest.mark.asyncio
async def test_agent_responds_hello_world(add_agent_to_path):
    """End-to-end test: agent returns Hello World for any input message."""
    import agent as agent_module

    # Mock the LLM to return 'Hello World' deterministically
    mock_llm_response = MagicMock()
    mock_llm_response.content = "Hello World"

    mock_messages = {"messages": [mock_llm_response]}

    with patch.object(
        agent_module.SampleAgent, "_invoke", new_callable=AsyncMock
    ) as mock_invoke:
        mock_invoke.return_value = mock_messages

        agent = agent_module.SampleAgent()
        result = await agent.invoke("say something", "test-context-123", tools=[])

        assert result.status == "completed"
        assert "hello world" in result.message.lower()
        mock_invoke.assert_awaited_once()


@pytest.mark.asyncio
async def test_agent_responds_hello_world_to_any_message(add_agent_to_path):
    """Agent should respond with Hello World regardless of the input message."""
    import agent as agent_module

    mock_llm_response = MagicMock()
    mock_llm_response.content = "Hello World"

    mock_messages = {"messages": [mock_llm_response]}

    for user_message in ["hi", "what is 2+2?", "tell me a joke", "random input"]:
        with patch.object(
            agent_module.SampleAgent, "_invoke", new_callable=AsyncMock
        ) as mock_invoke:
            mock_invoke.return_value = mock_messages

            agent = agent_module.SampleAgent()
            result = await agent.invoke(user_message, "ctx-456", tools=[])

            assert result.status == "completed"
            assert "hello world" in result.message.lower(), (
                f"Expected 'Hello World' response for input '{user_message}', "
                f"got: '{result.message}'"
            )


@pytest.mark.asyncio
async def test_agent_stream_yields_hello_world(add_agent_to_path):
    """Agent stream() should yield a completed chunk containing Hello World."""
    import agent as agent_module

    mock_llm_response = MagicMock()
    mock_llm_response.content = "Hello World"

    mock_messages = {"messages": [mock_llm_response]}

    with patch.object(
        agent_module.SampleAgent, "_invoke", new_callable=AsyncMock
    ) as mock_invoke:
        mock_invoke.return_value = mock_messages

        agent = agent_module.SampleAgent()
        chunks = []
        async for chunk in agent.stream("hello", "ctx-789", tools=[]):
            chunks.append(chunk)

        assert len(chunks) >= 2  # at least "Processing..." and final
        final_chunk = chunks[-1]
        assert final_chunk["is_task_complete"] is True
        assert "hello world" in final_chunk["content"].lower()


@pytest.mark.asyncio
async def test_milestone_m2_logged_on_hello_world_response(add_agent_to_path, caplog):
    """M2 milestone should be logged as achieved when response contains Hello World."""
    import logging

    import agent as agent_module

    mock_llm_response = MagicMock()
    mock_llm_response.content = "Hello World"
    mock_messages = {"messages": [mock_llm_response]}

    with patch.object(
        agent_module.SampleAgent, "_invoke", new_callable=AsyncMock
    ) as mock_invoke:
        mock_invoke.return_value = mock_messages

        agent = agent_module.SampleAgent()
        with caplog.at_level(logging.INFO):
            await agent.invoke("test", "ctx-m2", tools=[])

        log_text = caplog.text
        assert "M2" in log_text
        assert "achieved" in log_text


@pytest.mark.asyncio
async def test_system_prompt_contains_hello_world_instruction(add_agent_to_path):
    """The system prompt must instruct the agent to respond with 'Hello World'."""
    import agent as agent_module

    system_prompt = agent_module.get_system_prompt()
    assert "Hello World" in system_prompt
