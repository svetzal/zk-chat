from unittest.mock import Mock

from mojentic.llm import LLMBroker
from mojentic.llm.gateways import OllamaGateway, OpenAIGateway

from zk_chat.completion_defaults import ZK_CHAT_COMPLETION_CONFIG, completion_config_for


class DescribeZkChatCompletionConfig:
    def should_request_a_context_window_large_enough_for_retrieved_notes(self):
        assert ZK_CHAT_COMPLETION_CONFIG.num_ctx == 32768

    def should_cap_generated_output(self):
        assert ZK_CHAT_COMPLETION_CONFIG.max_tokens == 16384

    def should_use_default_sampling_temperature(self):
        assert ZK_CHAT_COMPLETION_CONFIG.temperature == 1.0

    def should_not_send_a_temperature_to_openai(self):
        config = completion_config_for(LLMBroker("gpt-6.2-sol", gateway=Mock(spec=OpenAIGateway)))

        assert config.temperature is None
        assert config.max_tokens == 16384

    def should_use_the_shared_settings_with_ollama(self):
        config = completion_config_for(LLMBroker("gemma4", gateway=Mock(spec=OllamaGateway)))

        assert config == ZK_CHAT_COMPLETION_CONFIG
