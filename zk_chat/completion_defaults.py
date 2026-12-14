"""Completion settings shared by every LLM request zk-chat makes.

mojentic leaves temperature, context window and output limit unset unless
the caller supplies them. zk-chat pins the values it has always relied on so
Ollama keeps a context window large enough for retrieved notes and tool output.
"""

from mojentic.llm import CompletionConfig, LLMBroker
from mojentic.llm.gateways import OpenAIGateway

ZK_CHAT_COMPLETION_CONFIG = CompletionConfig(temperature=1.0, num_ctx=32768, max_tokens=16384)


def completion_config_for(llm: LLMBroker) -> CompletionConfig:
    """Return the shared settings, without the temperature when ``llm`` uses OpenAI.

    OpenAI's reasoning models reject a request that has a temperature, and 1.0 is already
    the default of the models that accept one.
    """
    if isinstance(llm.adapter, OpenAIGateway):
        return ZK_CHAT_COMPLETION_CONFIG.model_copy(update={"temperature": None})
    return ZK_CHAT_COMPLETION_CONFIG
