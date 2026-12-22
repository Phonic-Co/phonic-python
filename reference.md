# Reference
## Agents
<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">list</a>(...) -> AgentsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all agents in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list agents for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">create</a>(...) -> AgentsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new agent in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, CreateAgentRequestTemplateVariablesValue, CreateAgentRequestPronunciationDictionaryItem, CreateAgentRequestConfigurationEndpoint
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.create(
    project="main",
    name="support-agent",
    phone_number="assign-automatically",
    timezone="America/Los_Angeles",
    voice_id="sabrina",
    audio_speed=1,
    background_noise_level=0,
    generate_welcome_message=False,
    is_welcome_message_interruptible=True,
    welcome_message="Hi {{customer_name}}. How can I help you today?",
    system_prompt="You are an expert in {{subject}}. Be friendly, helpful and concise.",
    template_variables={
        "customer_name": CreateAgentRequestTemplateVariablesValue(
            default_value="David",
        ),
        "subject": CreateAgentRequestTemplateVariablesValue(
            default_value="Chess",
        )
    },
    tools=[
        "keypad_input"
    ],
    generate_no_input_poke_text=True,
    no_input_poke_sec=30,
    default_language="en",
    additional_languages=[
        "es"
    ],
    multilingual_mode="request",
    push_to_talk=False,
    boosted_keywords=[
        "Load ID",
        "dispatch"
    ],
    pronunciation_dictionary=[
        CreateAgentRequestPronunciationDictionaryItem(
            word="Phuket",
            pronunciation="Poo-ket",
        )
    ],
    min_words_to_interrupt=1,
    turn_taking="standard",
    max_conversation_duration_sec=7200,
    detect_voicemail_tone=True,
    input_modality="speech",
    output_modality="speech",
    welcome_message_delay_ms=0,
    configuration_endpoint=CreateAgentRequestConfigurationEndpoint(
        url="https://api.example.com/config",
        headers={
            "Authorization": "Bearer token123"
        },
        timeout_ms=7000,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateAgentRequest` 
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to create the agent in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">upsert</a>(...) -> AgentsUpsertResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upserts an agent by name. If an agent with the same name already exists, it will be updated. Otherwise, it will be created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, CreateAgentRequestTemplateVariablesValue, CreateAgentRequestPronunciationDictionaryItem, CreateAgentRequestConfigurationEndpoint
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.upsert(
    project="main",
    name="support-agent",
    phone_number="assign-automatically",
    timezone="America/Los_Angeles",
    voice_id="sabrina",
    audio_speed=1,
    background_noise_level=0,
    generate_welcome_message=False,
    is_welcome_message_interruptible=True,
    welcome_message="Hi {{customer_name}}. How can I help you today?",
    system_prompt="You are an expert in {{subject}}. Be friendly, helpful and concise.",
    template_variables={
        "customer_name": CreateAgentRequestTemplateVariablesValue(
            default_value="David",
        ),
        "subject": CreateAgentRequestTemplateVariablesValue(
            default_value="Chess",
        )
    },
    tools=[
        "keypad_input"
    ],
    generate_no_input_poke_text=True,
    no_input_poke_sec=30,
    default_language="en",
    additional_languages=[
        "es"
    ],
    multilingual_mode="request",
    push_to_talk=False,
    boosted_keywords=[
        "Load ID",
        "dispatch"
    ],
    pronunciation_dictionary=[
        CreateAgentRequestPronunciationDictionaryItem(
            word="Phuket",
            pronunciation="Poo-ket",
        )
    ],
    min_words_to_interrupt=1,
    turn_taking="standard",
    max_conversation_duration_sec=7200,
    detect_voicemail_tone=True,
    input_modality="speech",
    output_modality="speech",
    welcome_message_delay_ms=0,
    configuration_endpoint=CreateAgentRequestConfigurationEndpoint(
        url="https://api.example.com/config",
        headers={
            "Authorization": "Bearer token123"
        },
        timeout_ms=7000,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Deprecated alias of `slug`; agents have no separate display name. If both `name` and `slug` are provided, `slug` takes precedence and `name` is set to the same value. Can only contain lowercase letters, numbers and hyphens. Must be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — URL-friendly agent slug, which also serves as the agent's `name`. Can only contain lowercase letters, numbers and hyphens. Must be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[CreateAgentRequestPhoneNumber]` — When set to `null`, the agent will not be associated with a phone number. When set to `"assign-automatically"`, the agent will be assigned a random phone number. When set to `"custom"`, you must provide `custom_phone_numbers`.
    
</dd>
</dl>

<dl>
<dd>

**custom_phone_number:** `typing.Optional[str]` — The custom phone number to use for the agent in E.164 format (e.g., +1234567890). This field is deprecated. Use `custom_phone_numbers` instead.
    
</dd>
</dl>

<dl>
<dd>

**custom_phone_numbers:** `typing.Optional[typing.List[str]]` — Array of custom phone numbers in E.164 format (e.g., ["+1234567890", "+0987654321"]). The agent will be able to receive phone calls on any of these numbers. Required when `phone_number` is set to `"custom"`. All phone numbers must be unique.
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` — The timezone of the agent. Used to format system variables like `{{system_time}}`.
    
</dd>
</dl>

<dl>
<dd>

**voice_id:** `typing.Optional[str]` — The voice ID to use.
    
</dd>
</dl>

<dl>
<dd>

**additional_voice_ids:** `typing.Optional[typing.List[str]]` — Additional voice IDs that, together with `voice_id`, form the agent's voice set. Each conversation is assigned one voice from the set, chosen at random with equal probability. Must not include `voice_id` and must not contain duplicates.
    
</dd>
</dl>

<dl>
<dd>

**audio_format:** `typing.Optional[CreateAgentRequestAudioFormat]` — The audio format of the agent.
    
</dd>
</dl>

<dl>
<dd>

**audio_speed:** `typing.Optional[float]` — The audio speed of the agent.
    
</dd>
</dl>

<dl>
<dd>

**background_noise_level:** `typing.Optional[float]` — The background noise level of the agent.
    
</dd>
</dl>

<dl>
<dd>

**background_noise:** `typing.Optional[CreateAgentRequestBackgroundNoise]` — The background noise type. Can be "office", "call-center", "coffee-shop", or null.
    
</dd>
</dl>

<dl>
<dd>

**generate_welcome_message:** `typing.Optional[bool]` — When `true`, the welcome message will be automatically generated and the `welcome_message` field will be ignored. When omitted, defaults to `false` if a non-empty `welcome_message` is provided, and `true` otherwise.
    
</dd>
</dl>

<dl>
<dd>

**is_welcome_message_interruptible:** `typing.Optional[bool]` — When `false`, the welcome message will not be interruptible by the user.
    
</dd>
</dl>

<dl>
<dd>

**websocket_timeout_sec:** `typing.Optional[int]` — Number of seconds of inactivity before the conversation WebSocket is closed.
    
</dd>
</dl>

<dl>
<dd>

**listen_only_inbound_enabled:** `typing.Optional[bool]` — Play an uninterruptible welcome message on incoming calls, then transcribe the caller without responding. Silence timeout and call duration limits still apply.
    
</dd>
</dl>

<dl>
<dd>

**listen_only_inbound_message:** `typing.Optional[str]` — Welcome message for listen-only incoming calls. Can contain template variables like `{{customer_name}}`. Must be nonempty when `listen_only_inbound_enabled` is `true`. Replaces `welcome_message` for these calls, regardless of `generate_welcome_message`.
    
</dd>
</dl>

<dl>
<dd>

**welcome_message:** `typing.Optional[str]` — Message to play when the conversation starts. Can contain template variables like `{{customer_name}}`. Ignored when `generate_welcome_message` is `true`.
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` — Instructions for the conversation. Can contain template variables like `{{subject}}`.
    
</dd>
</dl>

<dl>
<dd>

**template_variables:** `typing.Optional[typing.Dict[str, CreateAgentRequestTemplateVariablesValue]]` — Template variables saved on the agent, keyed by snake_case variable name, for use in the welcome message and the system prompt. Each value is an object such as `{"default_value": "Sarah"}`, not a plain string. Leave a variable out to require every conversation to provide it. To set values for a single conversation, pass plain strings in that conversation's `template_variables` instead.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[CreateAgentRequestToolsItem]]` — Array of built-in or custom tool names to use.
    
</dd>
</dl>

<dl>
<dd>

**built_in_tool_configs:** `typing.Optional[BuiltInToolConfigs]` — Configuration overrides for built-in tools, keyed by built-in tool ID: `tool_natural_conversation_ending`, `tool_keypad_input`, `tool_web_search`, `tool_web_fetch`, or `tool_choose_not_to_respond` (the tool name prefixed with `tool_`; bare tool names such as `natural_conversation_ending` are rejected). Built-in tools not listed here use their default configuration.
    
</dd>
</dl>

<dl>
<dd>

**tasks:** `typing.Optional[typing.List[Task]]` — Array of task objects with `name` and `description` fields.
    
</dd>
</dl>

<dl>
<dd>

**generate_no_input_poke_text:** `typing.Optional[bool]` — Whether the agent writes the no-input prompt from the conversation so far instead of repeating `no_input_poke_text`.
    
</dd>
</dl>

<dl>
<dd>

**no_input_poke_sec:** `typing.Optional[int]` — Seconds of silence before the agent prompts the user. `null` disables the prompt.
    
</dd>
</dl>

<dl>
<dd>

**no_input_poke_text:** `typing.Optional[str]` — The prompt the agent speaks after `no_input_poke_sec` of silence. Ignored when `generate_no_input_poke_text` is true. Prefer this to sending `say` from your own timer: the agent knows the user went quiet, and the timer waits while the agent is speaking.
    
</dd>
</dl>

<dl>
<dd>

**no_input_end_conversation_sec:** `typing.Optional[int]` — Seconds of silence before ending the conversation.
    
</dd>
</dl>

<dl>
<dd>

**enable_assistant_backchannel:** `typing.Optional[bool]` — When `true`, the assistant will produce backchannel responses (e.g. "mm-hmm") while the user is speaking.
    
</dd>
</dl>

<dl>
<dd>

**assistant_backchannel_aggressiveness:** `typing.Optional[float]` — How aggressively the assistant produces backchannel responses. Only relevant when `enable_assistant_backchannel` is `true`.
    
</dd>
</dl>

<dl>
<dd>

**data_retention_policy:** `typing.Optional[DataRetentionPolicy]` — Controls how long transcripts and audio recordings are retained before deletion. Custom deletion windows and zero data retention require the Enterprise plan. On other plans only the default policy, which retains transcripts and audio indefinitely, is accepted; any other policy returns `403` with code `data_retention_not_allowed`.
    
</dd>
</dl>

<dl>
<dd>

**default_language:** `typing.Optional[LanguageCode]` — ISO 639-1 language code that sets the agent's default language to recognize and speak. Welcome message and no input poke text should be in this language.
    
</dd>
</dl>

<dl>
<dd>

**additional_languages:** `typing.Optional[typing.List[LanguageCode]]` — Array of additional ISO 639-1 language codes that the agent should be able to recognize and speak. Should not include `default_language`. When `multilingual_mode` is `"auto"`, a maximum of 2 additional languages is allowed.
    
</dd>
</dl>

<dl>
<dd>

**languages:** `typing.Optional[typing.List[LanguageCode]]` — Array of ISO 639-1 language codes that the agent should be able to recognize. This field is deprecated. Use `default_language` and `additional_languages` instead.
    
</dd>
</dl>

<dl>
<dd>

**multilingual_mode:** `typing.Optional[CreateAgentRequestMultilingualMode]` — If `"auto"`, each user audio is automatically identified for the language to respond in. If `"request"`, user must request to change language (recommended). If `"initial"` the first turn user audio determines the language for the rest of the conversation.
    
</dd>
</dl>

<dl>
<dd>

**push_to_talk:** `typing.Optional[bool]` — Push to talk mode. User must send mute/unmute messages to turn on/off listening to audio. Defaults to false.
    
</dd>
</dl>

<dl>
<dd>

**intelligence_level:** `typing.Optional[CreateAgentRequestIntelligenceLevel]` — The intelligence level of the agent. `high` uses a more capable model for more complex reasoning, while `standard` is optimized for lower latency.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateAgentRequestModel]` — The Phonic speech-to-speech model to generate with. `phonic-latest` uses the newest Phonic model and `phonic-1-latest` the newest Phonic 1 model, so an agent on one moves to new models as they ship. Omit it to use the current default model.
    
</dd>
</dl>

<dl>
<dd>

**phonic_model:** `typing.Optional[CreateAgentRequestPhonicModel]` — The Phonic speech-to-speech model to generate with. This field is deprecated. Use `model` instead.
    
</dd>
</dl>

<dl>
<dd>

**boosted_keywords:** `typing.Optional[typing.List[str]]` — These words, or short phrases, will be more accurately recognized by the agent.
    
</dd>
</dl>

<dl>
<dd>

**pronunciation_dictionary:** `typing.Optional[typing.List[CreateAgentRequestPronunciationDictionaryItem]]` — Array of `{ word, pronunciation }` entries. Words must be unique.
    
</dd>
</dl>

<dl>
<dd>

**min_words_to_interrupt:** `typing.Optional[int]` — Minimum number of words required to interrupt the assistant.
    
</dd>
</dl>

<dl>
<dd>

**turn_taking:** `typing.Optional[CreateAgentRequestTurnTaking]` — How long the agent waits after the user stops speaking before taking its turn. `"eager"` responds fastest; `"very_patient"` waits the longest.
    
</dd>
</dl>

<dl>
<dd>

**max_conversation_duration_sec:** `typing.Optional[int]` — Maximum duration of a conversation in seconds. When the limit is reached, the conversation is ended.
    
</dd>
</dl>

<dl>
<dd>

**detect_voicemail_tone:** `typing.Optional[bool]` — Whether to listen for the beep at the end of a voicemail greeting and tell the agent when it hears one. Runs during the first 45 seconds of outbound phone calls and WebSocket conversations, and never on inbound phone calls.
    
</dd>
</dl>

<dl>
<dd>

**input_modality:** `typing.Optional[CreateAgentRequestInputModality]` — How the user talks to the agent. `"speech"` takes user audio; `"text"` takes typed user turns sent with `generate_reply` and `user_message`. Must match `output_modality`. Agents with `"text"` modality cannot have phone numbers. `"text"` is enabled only by request; contact the Phonic team to turn it on for your organization. For testing an agent with text, you can use [turn replay](/docs/build/agents/replay) (`POST /conversation_items/{id}/replay`) or [`POST /responses`](/api-reference/responses/create).
    
</dd>
</dl>

<dl>
<dd>

**output_modality:** `typing.Optional[CreateAgentRequestOutputModality]` — How the agent replies. `"speech"` streams synthesized audio; `"text"` sends text only. Must match `input_modality`. `"text"` is enabled only by request; see `input_modality`.
    
</dd>
</dl>

<dl>
<dd>

**welcome_message_delay_ms:** `typing.Optional[int]` — Milliseconds to wait before playing the welcome message.
    
</dd>
</dl>

<dl>
<dd>

**configuration_endpoint:** `typing.Optional[CreateAgentRequestConfigurationEndpoint]` — When not `null`, at the beginning of the conversation the agent will make a POST request to this endpoint to get configuration options.
    
</dd>
</dl>

<dl>
<dd>

**inbound_rollout:** `typing.Optional[float]` — Float between 0.0 and 1.0 representing the percentage of inbound calls handled by Agent. Defaults to `1.0`. Requires `phone_number` to be set when less than 1.0.
    
</dd>
</dl>

<dl>
<dd>

**inbound_rollout_forward_phone_number:** `typing.Optional[str]` — E.164 formatted phone number where non-agent calls will be forwarded. Required when `inbound_rollout < 1.0`, must be `null` when `inbound_rollout = 1.0`. Defaults to `null`.
    
</dd>
</dl>

<dl>
<dd>

**vad_prebuffer_duration_ms:** `typing.Optional[int]` — Voice activity detection prebuffer duration in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_min_speech_duration_ms:** `typing.Optional[int]` — Minimum speech duration for voice activity detection in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_min_silence_duration_ms:** `typing.Optional[int]` — Minimum silence duration for voice activity detection in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_threshold:** `typing.Optional[float]` — Voice activity detection threshold. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**enable_redaction:** `typing.Optional[bool]` — When `true`, PII and PHI are redacted from text transcripts (e.g. replaced with tags like `[PHONE]`) and bleeped from audio recordings after the conversation ends. Requires the Enterprise plan; setting it to `true` on other plans returns `403` with code `redaction_not_allowed`.
    
</dd>
</dl>

<dl>
<dd>

**redaction_entities:** `typing.Optional[typing.List[CreateAgentRequestRedactionEntitiesItem]]` — The types of PII and PHI to redact when `enable_redaction` is `true`. `null` redacts all PII and PHI. Must contain at least one item when not `null`.
    
</dd>
</dl>

<dl>
<dd>

**enable_watermarking:** `typing.Optional[bool]` — When `true`, an inaudible watermark is embedded in the audio the agent generates.
    
</dd>
</dl>

<dl>
<dd>

**mcp_server_ids:** `typing.Optional[typing.List[str]]` — Array of MCP server IDs to make available to the agent.
    
</dd>
</dl>

<dl>
<dd>

**observability_integrations:** `typing.Optional[typing.List[typing.Literal]]` — Names of observability integrations to enable for the agent. Each must be one of the supported providers.
    
</dd>
</dl>

<dl>
<dd>

**external_storage_policy:** `typing.Optional[str]` — Name of an external storage policy in the same project that conversation artifacts are delivered to. Requires zero data retention.
    
</dd>
</dl>

<dl>
<dd>

**outbound_number_pool:** `typing.Optional[OutboundNumberPool]` — Pool of phone numbers used for outbound calls. Set to `null` to remove the pool.
    
</dd>
</dl>

<dl>
<dd>

**procedure_ids:** `typing.Optional[typing.List[str]]` — Array of procedure IDs associated with the agent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">get</a>(...) -> AgentsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an agent by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.get(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent to get.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">delete</a>(...) -> AgentsDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an agent by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.delete(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent to delete.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">update</a>(...) -> AgentsUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an agent by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment
from phonic.agents import UpdateAgentRequestTemplateVariablesValue, UpdateAgentRequestPronunciationDictionaryItem, UpdateAgentRequestConfigurationEndpoint

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.update(
    name_or_id="nameOrId",
    project="main",
    name="updated-support-agent",
    phone_number="assign-automatically",
    timezone="America/Los_Angeles",
    voice_id="sabrina",
    audio_speed=1,
    background_noise_level=0,
    generate_welcome_message=False,
    is_welcome_message_interruptible=True,
    welcome_message="Hi {{customer_name}}. How can I help you today?",
    system_prompt="You are an expert in {{subject}}. Be friendly, helpful and concise.",
    template_variables={
        "customer_name": UpdateAgentRequestTemplateVariablesValue(
            default_value="David",
        ),
        "subject": UpdateAgentRequestTemplateVariablesValue(
            default_value="Chess",
        )
    },
    tools=[
        "keypad_input"
    ],
    generate_no_input_poke_text=True,
    no_input_poke_sec=30,
    default_language="en",
    additional_languages=[
        "es"
    ],
    multilingual_mode="request",
    push_to_talk=False,
    boosted_keywords=[
        "Load ID",
        "dispatch"
    ],
    pronunciation_dictionary=[
        UpdateAgentRequestPronunciationDictionaryItem(
            word="Phuket",
            pronunciation="Poo-ket",
        )
    ],
    min_words_to_interrupt=1,
    turn_taking="standard",
    max_conversation_duration_sec=7200,
    detect_voicemail_tone=True,
    input_modality="speech",
    output_modality="speech",
    welcome_message_delay_ms=0,
    configuration_endpoint=UpdateAgentRequestConfigurationEndpoint(
        url="https://api.example.com/config",
        headers={
            "Authorization": "Bearer token123"
        },
        timeout_ms=7000,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent to update.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Deprecated alias of `slug`; agents have no separate display name. If both `name` and `slug` are provided, `slug` takes precedence and `name` is set to the same value. Can only contain lowercase letters, numbers and hyphens. Must be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — URL-friendly agent slug, which also serves as the agent's `name`. Can only contain lowercase letters, numbers and hyphens. Must be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[UpdateAgentRequestPhoneNumber]` — When set to `null`, the agent will not be associated with a phone number anymore. When set to `"assign-automatically"`, the agent will be assigned a random phone number if it doesn't have one yet. If the agent already has a phone number, `"assign-automatically"` has no effect. When set to `"custom"`, you must provide `custom_phone_numbers`.
    
</dd>
</dl>

<dl>
<dd>

**custom_phone_number:** `typing.Optional[str]` — The custom phone number to use for the agent in E.164 format (e.g., +1234567890). This field is deprecated. Use `custom_phone_numbers` instead.
    
</dd>
</dl>

<dl>
<dd>

**custom_phone_numbers:** `typing.Optional[typing.List[str]]` — Array of custom phone numbers in E.164 format (e.g., ["+1234567890", "+0987654321"]). The agent will be able to receive phone calls on any of these numbers. Required when `phone_number` is set to `"custom"`. All phone numbers must be unique.
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` — The timezone of the agent. Used to format system variables like `{{system_time}}`.
    
</dd>
</dl>

<dl>
<dd>

**voice_id:** `typing.Optional[str]` — The voice ID to use.
    
</dd>
</dl>

<dl>
<dd>

**additional_voice_ids:** `typing.Optional[typing.List[str]]` — Additional voice IDs that, together with `voice_id`, form the agent's voice set. Each conversation is assigned one voice from the set, chosen at random with equal probability. Must not include `voice_id` and must not contain duplicates.
    
</dd>
</dl>

<dl>
<dd>

**audio_format:** `typing.Optional[UpdateAgentRequestAudioFormat]` — The audio format of the agent.
    
</dd>
</dl>

<dl>
<dd>

**audio_speed:** `typing.Optional[float]` — The audio speed of the agent.
    
</dd>
</dl>

<dl>
<dd>

**background_noise_level:** `typing.Optional[float]` — The background noise level of the agent.
    
</dd>
</dl>

<dl>
<dd>

**background_noise:** `typing.Optional[UpdateAgentRequestBackgroundNoise]` — The background noise type. Can be "office", "call-center", "coffee-shop", or null.
    
</dd>
</dl>

<dl>
<dd>

**generate_welcome_message:** `typing.Optional[bool]` — When `true`, the welcome message will be automatically generated and the `welcome_message` field will be ignored. When omitted and a non-empty `welcome_message` is provided, defaults to `false`.
    
</dd>
</dl>

<dl>
<dd>

**is_welcome_message_interruptible:** `typing.Optional[bool]` — When `false`, the welcome message will not be interruptible by the user.
    
</dd>
</dl>

<dl>
<dd>

**websocket_timeout_sec:** `typing.Optional[int]` — Number of seconds of inactivity before the conversation WebSocket is closed.
    
</dd>
</dl>

<dl>
<dd>

**listen_only_inbound_enabled:** `typing.Optional[bool]` — Play an uninterruptible welcome message on incoming calls, then transcribe the caller without responding. Silence timeout and call duration limits still apply.
    
</dd>
</dl>

<dl>
<dd>

**listen_only_inbound_message:** `typing.Optional[str]` — Welcome message for listen-only incoming calls. Can contain template variables like `{{customer_name}}`. Must be nonempty when `listen_only_inbound_enabled` is `true`. Replaces `welcome_message` for these calls, regardless of `generate_welcome_message`.
    
</dd>
</dl>

<dl>
<dd>

**welcome_message:** `typing.Optional[str]` — Message to play when the conversation starts. Can contain template variables like `{{customer_name}}`. Ignored when `generate_welcome_message` is `true`.
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` — Instructions for the conversation. Can contain template variables like `{{subject}}`.
    
</dd>
</dl>

<dl>
<dd>

**template_variables:** `typing.Optional[typing.Dict[str, UpdateAgentRequestTemplateVariablesValue]]` — Template variables saved on the agent, keyed by snake_case variable name, for use in the welcome message and the system prompt. Each value is an object such as `{"default_value": "Sarah"}`, not a plain string. Leave a variable out to require every conversation to provide it. To set values for a single conversation, pass plain strings in that conversation's `template_variables` instead.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[UpdateAgentRequestToolsItem]]` — Array of built-in or custom tool names to use.
    
</dd>
</dl>

<dl>
<dd>

**built_in_tool_configs:** `typing.Optional[BuiltInToolConfigs]` — Configuration overrides for built-in tools, keyed by built-in tool ID: `tool_natural_conversation_ending`, `tool_keypad_input`, `tool_web_search`, `tool_web_fetch`, or `tool_choose_not_to_respond` (the tool name prefixed with `tool_`; bare tool names such as `natural_conversation_ending` are rejected). Replaces the agent's stored map; built-in tools not listed here use their default configuration.
    
</dd>
</dl>

<dl>
<dd>

**tasks:** `typing.Optional[typing.List[Task]]` — Array of task objects with `name` and `description` fields.
    
</dd>
</dl>

<dl>
<dd>

**generate_no_input_poke_text:** `typing.Optional[bool]` — Whether the agent writes the no-input prompt from the conversation so far instead of repeating `no_input_poke_text`.
    
</dd>
</dl>

<dl>
<dd>

**no_input_poke_sec:** `typing.Optional[int]` — Seconds of silence before the agent prompts the user. `null` disables the prompt.
    
</dd>
</dl>

<dl>
<dd>

**no_input_poke_text:** `typing.Optional[str]` — The prompt the agent speaks after `no_input_poke_sec` of silence. Ignored when `generate_no_input_poke_text` is true. Prefer this to sending `say` from your own timer: the agent knows the user went quiet, and the timer waits while the agent is speaking.
    
</dd>
</dl>

<dl>
<dd>

**no_input_end_conversation_sec:** `typing.Optional[int]` — Seconds of silence before ending the conversation.
    
</dd>
</dl>

<dl>
<dd>

**enable_assistant_backchannel:** `typing.Optional[bool]` — When `true`, the assistant will produce backchannel responses (e.g. "mm-hmm") while the user is speaking.
    
</dd>
</dl>

<dl>
<dd>

**assistant_backchannel_aggressiveness:** `typing.Optional[float]` — How aggressively the assistant produces backchannel responses. Only relevant when `enable_assistant_backchannel` is `true`.
    
</dd>
</dl>

<dl>
<dd>

**data_retention_policy:** `typing.Optional[DataRetentionPolicy]` — Controls how long transcripts and audio recordings are retained before deletion. Custom deletion windows and zero data retention require the Enterprise plan. On other plans only the default policy, which retains transcripts and audio indefinitely, is accepted; any other policy returns `403` with code `data_retention_not_allowed`. Resubmitting the agent's current policy is allowed.
    
</dd>
</dl>

<dl>
<dd>

**outbound_number_pool:** `typing.Optional[OutboundNumberPool]` — Pool of phone numbers used for outbound calls. Set to `null` to remove the pool.
    
</dd>
</dl>

<dl>
<dd>

**procedure_ids:** `typing.Optional[typing.List[str]]` — Array of procedure IDs associated with the agent.
    
</dd>
</dl>

<dl>
<dd>

**integrations:** `typing.Optional[typing.List[AgentIntegration]]` — Array of third-party integrations enabled for the agent.
    
</dd>
</dl>

<dl>
<dd>

**default_language:** `typing.Optional[LanguageCode]` — ISO 639-1 language code that sets the agent's default language to recognize and speak. Welcome message and no input poke text should be in this language.
    
</dd>
</dl>

<dl>
<dd>

**additional_languages:** `typing.Optional[typing.List[LanguageCode]]` — Array of additional ISO 639-1 language codes that the agent should be able to recognize and speak. Should not include `default_language`. When `multilingual_mode` is `"auto"`, a maximum of 2 additional languages is allowed.
    
</dd>
</dl>

<dl>
<dd>

**languages:** `typing.Optional[typing.List[LanguageCode]]` — Array of ISO 639-1 language codes that the agent should be able to recognize. This field is deprecated. Use `default_language` and `additional_languages` instead.
    
</dd>
</dl>

<dl>
<dd>

**multilingual_mode:** `typing.Optional[UpdateAgentRequestMultilingualMode]` — If `"auto"`, each user audio is automatically identified for the language to respond in. If `"request"`, user must request to change language (recommended). If `"initial"` the first turn user audio determines the language for the rest of the conversation.
    
</dd>
</dl>

<dl>
<dd>

**push_to_talk:** `typing.Optional[bool]` — Push to talk mode. User must send mute/unmute messages to turn on/off listening to audio. Defaults to false.
    
</dd>
</dl>

<dl>
<dd>

**intelligence_level:** `typing.Optional[UpdateAgentRequestIntelligenceLevel]` — The intelligence level of the agent. `high` uses a more capable model for more complex reasoning, while `standard` is optimized for lower latency.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[UpdateAgentRequestModel]` — The Phonic speech-to-speech model to generate with. `phonic-latest` uses the newest Phonic model and `phonic-1-latest` the newest Phonic 1 model, so an agent on one moves to new models as they ship. Omit it to use the current default model.
    
</dd>
</dl>

<dl>
<dd>

**phonic_model:** `typing.Optional[UpdateAgentRequestPhonicModel]` — The Phonic speech-to-speech model to generate with. This field is deprecated. Use `model` instead.
    
</dd>
</dl>

<dl>
<dd>

**boosted_keywords:** `typing.Optional[typing.List[str]]` — These words, or short phrases, will be more accurately recognized by the agent.
    
</dd>
</dl>

<dl>
<dd>

**pronunciation_dictionary:** `typing.Optional[typing.List[UpdateAgentRequestPronunciationDictionaryItem]]` — Array of `{ word, pronunciation }` entries. Words must be unique.
    
</dd>
</dl>

<dl>
<dd>

**min_words_to_interrupt:** `typing.Optional[int]` — Minimum number of words required to interrupt the assistant.
    
</dd>
</dl>

<dl>
<dd>

**turn_taking:** `typing.Optional[UpdateAgentRequestTurnTaking]` — How long the agent waits after the user stops speaking before taking its turn. `"eager"` responds fastest; `"very_patient"` waits the longest.
    
</dd>
</dl>

<dl>
<dd>

**max_conversation_duration_sec:** `typing.Optional[int]` — Maximum duration of a conversation in seconds. When the limit is reached, the conversation is ended.
    
</dd>
</dl>

<dl>
<dd>

**detect_voicemail_tone:** `typing.Optional[bool]` — Whether to listen for the beep at the end of a voicemail greeting and tell the agent when it hears one. Runs during the first 45 seconds of outbound phone calls and WebSocket conversations, and never on inbound phone calls.
    
</dd>
</dl>

<dl>
<dd>

**input_modality:** `typing.Optional[UpdateAgentRequestInputModality]` — How the user talks to the agent. `"speech"` takes user audio; `"text"` takes typed user turns sent with `generate_reply` and `user_message`. Must match `output_modality`. Agents with `"text"` modality cannot have phone numbers. `"text"` is enabled only by request; contact the Phonic team to turn it on for your organization. For testing an agent with text, you can use [turn replay](/docs/build/agents/replay) (`POST /conversation_items/{id}/replay`) or [`POST /responses`](/api-reference/responses/create).
    
</dd>
</dl>

<dl>
<dd>

**output_modality:** `typing.Optional[UpdateAgentRequestOutputModality]` — How the agent replies. `"speech"` streams synthesized audio; `"text"` sends text only. Must match `input_modality`. `"text"` is enabled only by request; see `input_modality`.
    
</dd>
</dl>

<dl>
<dd>

**welcome_message_delay_ms:** `typing.Optional[int]` — Milliseconds to wait before playing the welcome message.
    
</dd>
</dl>

<dl>
<dd>

**configuration_endpoint:** `typing.Optional[UpdateAgentRequestConfigurationEndpoint]` — When not `null`, at the beginning of the conversation the agent will make a POST request to this endpoint to get configuration options.
    
</dd>
</dl>

<dl>
<dd>

**inbound_rollout:** `typing.Optional[float]` — Float between 0.0 and 1.0 representing the percentage of inbound calls handled by Agent. Requires `phone_number` to be set when less than 1.0.
    
</dd>
</dl>

<dl>
<dd>

**inbound_rollout_forward_phone_number:** `typing.Optional[str]` — E.164 formatted phone number where non-agent calls will be forwarded. Required when `inbound_rollout < 1.0`, must be `null` when `inbound_rollout = 1.0`.
    
</dd>
</dl>

<dl>
<dd>

**vad_prebuffer_duration_ms:** `typing.Optional[int]` — Voice activity detection prebuffer duration in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_min_speech_duration_ms:** `typing.Optional[int]` — Minimum speech duration for voice activity detection in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_min_silence_duration_ms:** `typing.Optional[int]` — Minimum silence duration for voice activity detection in milliseconds. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**vad_threshold:** `typing.Optional[float]` — Voice activity detection threshold. Deprecated. Stored on the agent but ignored at runtime. Use `turn_taking`, or send VAD settings in the conversation config instead.
    
</dd>
</dl>

<dl>
<dd>

**enable_redaction:** `typing.Optional[bool]` — When `true`, PII and PHI are redacted from text transcripts (e.g. replaced with tags like `[PHONE]`) and bleeped from audio recordings after the conversation ends. Requires the Enterprise plan; turning it on for an agent on other plans returns `403` with code `redaction_not_allowed`.
    
</dd>
</dl>

<dl>
<dd>

**redaction_entities:** `typing.Optional[typing.List[UpdateAgentRequestRedactionEntitiesItem]]` — The types of PII and PHI to redact when `enable_redaction` is `true`. `null` redacts all PII and PHI. Must contain at least one item when not `null`.
    
</dd>
</dl>

<dl>
<dd>

**enable_watermarking:** `typing.Optional[bool]` — When `true`, an inaudible watermark is embedded in the audio the agent generates.
    
</dd>
</dl>

<dl>
<dd>

**mcp_server_ids:** `typing.Optional[typing.List[str]]` — Array of MCP server IDs to make available to the agent.
    
</dd>
</dl>

<dl>
<dd>

**observability_integrations:** `typing.Optional[typing.List[typing.Literal]]` — Names of observability integrations to enable for the agent. Each must be one of the supported providers.
    
</dd>
</dl>

<dl>
<dd>

**external_storage_policy:** `typing.Optional[str]` — Name of an external storage policy in the same project that conversation artifacts are delivered to. Set to `null` to stop delivering artifacts. Requires zero data retention.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">add_custom_phone_number</a>(...) -> AgentsAddCustomPhoneNumberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a bring-your-own phone number to an agent in the authenticated workspace and project. Use this to connect a phone number and SIP trunk the user is authorized to manage; it does not purchase a number or place a call. Stores the supplied SIP address and credentials for calls and transfers, and saves any configuration endpoint for calls on this number. The user must configure their SIP trunk to route inbound calls to Phonic. A configured endpoint receives requests during call setup; use only an endpoint the user intends Phonic to contact.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment
from phonic.agents import AgentsAddCustomPhoneNumberRequestConfigurationEndpoint, AgentsAddCustomPhoneNumberRequestSip

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.add_custom_phone_number(
    name_or_id="nameOrId",
    project="main",
    sip_address="X-Sip-Address",
    sip_auth_username="X-Sip-Auth-Username",
    sip_auth_password="X-Sip-Auth-Password",
    phone_number="+15551234567",
    configuration_endpoint=AgentsAddCustomPhoneNumberRequestConfigurationEndpoint(
        url="https://api.example.com/config",
        headers={
            "Authorization": "Bearer token123"
        },
        timeout_ms=7000,
    ),
    sip=AgentsAddCustomPhoneNumberRequestSip(
        transport="tls",
        media_encryption="required",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent.
    
</dd>
</dl>

<dl>
<dd>

**sip_address:** `str` — SIP address of the user's SIP trunk. Required. All three SIP headers (X-Sip-Address, X-Sip-Auth-Username, X-Sip-Auth-Password) must be provided. They are used for outbound calls and call transfers from the agent.
    
</dd>
</dl>

<dl>
<dd>

**sip_auth_username:** `str` — SIP auth username. Required. All three SIP headers (X-Sip-Address, X-Sip-Auth-Username, X-Sip-Auth-Password) must be provided. They are used for outbound calls and call transfers from the agent.
    
</dd>
</dl>

<dl>
<dd>

**sip_auth_password:** `str` — SIP auth password. Required. All three SIP headers (X-Sip-Address, X-Sip-Auth-Username, X-Sip-Auth-Password) must be provided. They are used for outbound calls and call transfers from the agent.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `str` — The E.164 formatted phone number to add (e.g., "+15551234567").
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**configuration_endpoint:** `typing.Optional[AgentsAddCustomPhoneNumberRequestConfigurationEndpoint]` — When not `null`, the agent will call this endpoint to get configuration options for calls on this phone number.
    
</dd>
</dl>

<dl>
<dd>

**sip:** `typing.Optional[AgentsAddCustomPhoneNumberRequestSip]` — SIP trunk settings for this phone number, applied to both its inbound trunk and the trunk created for each outbound call. Set at creation; remove and re-add the number to change them.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">delete_custom_phone_number</a>(...) -> AgentsDeleteCustomPhoneNumberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a custom phone number from an agent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.delete_custom_phone_number(
    name_or_id="nameOrId",
    project="main",
    phone_number="+15551234567",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `str` — The E.164 formatted phone number to remove (e.g., "+15551234567").
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">update_phone_number</a>(...) -> AgentsUpdatePhoneNumberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a phone number on an agent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment
from phonic.agents import AgentsUpdatePhoneNumberRequestConfigurationEndpoint

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.update_phone_number(
    name_or_id="nameOrId",
    project="main",
    phone_number="+15551234567",
    configuration_endpoint=AgentsUpdatePhoneNumberRequestConfigurationEndpoint(
        url="https://api.example.com/config",
        headers={
            "Authorization": "Bearer token123"
        },
        timeout_ms=7000,
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `str` — The E.164 formatted phone number to add (e.g., "+15551234567").
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**configuration_endpoint:** `typing.Optional[AgentsUpdatePhoneNumberRequestConfigurationEndpoint]` — When not `null`, the agent will call this endpoint to get configuration options for calls on this phone number.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">disable</a>(...) -> AgentsDisableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disables an agent by name or ID. A disabled agent cannot start conversations or be updated, except to release its phone numbers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.disable(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/phonic/agents/client.py">enable</a>(...) -> AgentsEnableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enables a previously disabled agent by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.agents.enable(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the agent.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the agent. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tools
<details><summary><code>client.tools.<a href="src/phonic/tools/client.py">list</a>(...) -> ToolsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all custom tools for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tools.list(
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list tools for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tools.<a href="src/phonic/tools/client.py">create</a>(...) -> ToolsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new tool in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ToolParameter
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tools.create(
    project="main",
    name="context_printer",
    description="Gets the specific context for fixing our printer",
    type="custom_context",
    execution_mode="sync",
    parameters=[
        ToolParameter(
            type="string",
            name="name",
            description="description",
            is_required=True,
        )
    ],
    require_speech_before_tool_call=False,
    forbid_speech_after_tool_call=False,
    allow_tool_chaining=True,
    context="Press the A button 5 times then gently shake the printer.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the tool. Must be snake_case and unique within the organization.
    
</dd>
</dl>

<dl>
<dd>

**description:** `str` — A description of what the tool does.
    
</dd>
</dl>

<dl>
<dd>

**type:** `CreateToolRequestType` — The type of tool. Each type accepts only its own fields, and a field from another type is rejected with a 400 error. Most execution flags are for custom_webhook and custom_websocket tools only. built_in_transfer_to_agent accepts only require_speech_before_tool_call, built_in_transfer_to_phone_number accepts require_speech_before_tool_call and uninterruptible, and the built_in_natural_conversation_ending, built_in_keypad_input, and built_in_choose_not_to_respond types accept none of them. Leave out any field your type doesn't accept; the field's presence is rejected, so sending it as false or null also fails. See [which tool types accept each flag](https://docs.phonic.ai/docs/build/tools/how_tools_execute#which-tool-types-accept-each-flag).
    
</dd>
</dl>

<dl>
<dd>

**execution_mode:** `CreateToolRequestExecutionMode` — Mode of operation. Only custom_webhook and custom_websocket tools can be async; every other type must be sync. Optional for built_in_natural_conversation_ending, built_in_keypad_input, and built_in_choose_not_to_respond tools, where it defaults to sync.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to create the tool in.
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[CreateToolRequestParameters]` 

The tool's parameters, either as a flat array of parameter definitions or as a raw JSON Schema object (use the object form for nested parameters).
When sending an array:
- For `custom_webhook` tools with POST method, each parameter must include a `location` field.
- For `custom_webhook` tools with GET method, `location` defaults to `"query_string"` if not specified.
- For `custom_websocket`, `built_in_transfer_to_phone_number`, and `built_in_transfer_to_agent` tools, `location` must not be specified.
- `parameter_locations` must not be sent, since placement is carried inline on each parameter.
When sending a JSON Schema object, `custom_webhook` tools supply parameter placement in `parameter_locations` instead.
Tools that cannot have parameters (`custom_context` and the `built_in_*` types) must send an empty array or omit the field.
    
</dd>
</dl>

<dl>
<dd>

**parameter_locations:** `typing.Optional[typing.Dict[str, CreateToolRequestParameterLocationsValue]]` 

Where each top-level parameter is sent in the webhook request, as a map from parameter name to location. Only for `custom_webhook` tools whose `parameters` are a raw JSON Schema object.
Every key must name a top-level parameter. For POST webhooks, every parameter needs an entry. For GET webhooks, entries default to `"query_string"` and `"request_body"` is not allowed.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_method:** `typing.Optional[CreateToolRequestEndpointMethod]` — Required for webhook tools. HTTP method for the webhook endpoint.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_url:** `typing.Optional[str]` — Required for webhook tools. Must be a publicly routable HTTPS URL without embedded credentials. May contain `{name}` placeholders in the path or query (not the scheme, host, port, or credentials), each filled by a required parameter with location `"url_path"`.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_headers:** `typing.Optional[typing.Dict[str, str]]` — Optional headers for webhook tools. Can't include `webhook-id`, `webhook-timestamp`, `webhook-signature`, `svix-id`, `svix-timestamp`, or `svix-signature` (case-insensitive); Phonic sets these to sign requests.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_timeout_ms:** `typing.Optional[int]` — Timeout for webhook tools.
    
</dd>
</dl>

<dl>
<dd>

**tool_call_output_timeout_ms:** `typing.Optional[int]` — Timeout for WebSocket tool responses.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` — The E.164 formatted phone number to transfer calls to. Set to null if the agent should determine the phone number.
    
</dd>
</dl>

<dl>
<dd>

**sip:** `typing.Optional[TransferSip]` — A SIP destination to transfer calls to instead of a phone number. Cannot be set together with phone_number, so phone_number must be null when sip is set. Only available for built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**dtmf:** `typing.Optional[str]` — DTMF digits to send after the transfer connects (e.g., "1234"). Defaults to null. Ignored when dynamic_dtmf is true.
    
</dd>
</dl>

<dl>
<dd>

**post_transfer_message:** `typing.Optional[str]` — Fixed line the agent speaks into the bridged call once the transfer connects. Defaults to null, meaning no announcement. Must be null when keep_listening is false, since Phonic drops out of the call and has no line to speak it on. Only available for built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**dynamic_dtmf:** `typing.Optional[bool]` — When true, the agent determines the DTMF digits at call time (and may choose to send none); the static dtmf is ignored.
    
</dd>
</dl>

<dl>
<dd>

**use_agent_phone_number:** `typing.Optional[bool]` — When true, Phonic will transfer the call using the agent's phone number. When false, Phonic will transfer the call using the phone number of the party to whom the agent is connected. This is only available for built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**detect_voicemail:** `typing.Optional[bool]` — When true, Phonic will listen in and tell the user if the transfer hits voicemail. This is only available for built_in_transfer_to_phone_number tools when use_agent_phone_number is true.
    
</dd>
</dl>

<dl>
<dd>

**keep_listening:** `typing.Optional[bool]` — When true, Phonic bridges the transfer and stays on the call. When false, Phonic drops out once the transfer connects, which requires use_agent_phone_number and detect_voicemail to be false and post_transfer_message to be null. Without DTMF the call is handed off with a SIP REFER; with DTMF (static or dynamic) Phonic bridges the call to send the digits and then detaches, leaving the two parties connected. Only available for built_in_transfer_to_phone_number tools. Defaults to the value of use_agent_phone_number.
    
</dd>
</dl>

<dl>
<dd>

**on_transfer_no_answer:** `typing.Optional[CreateToolRequestOnTransferNoAnswer]` — What happens when the transfer target does not answer before the ring timeout. `return_to_assistant` hands control back to the agent. `keep_retrying` keeps the caller on the line and re-dials the target until it answers, the caller hangs up, or a retry cap is reached, then returns to the assistant. `keep_retrying` only applies to bridged transfers, so it cannot be used when keep_listening is false. Only available for built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**agents_to_transfer_to:** `typing.Optional[typing.List[str]]` — Array of agent names that the LLM can choose from when transferring. Required for built_in_transfer_to_agent tools. All agents must exist in the same project as the tool.
    
</dd>
</dl>

<dl>
<dd>

**require_speech_before_tool_call:** `typing.Optional[bool]` — When true, forces the agent to speak before executing the tool. Available for custom_webhook, custom_websocket, custom_context, built_in_transfer_to_phone_number, and built_in_transfer_to_agent tools. The built_in_natural_conversation_ending and built_in_keypad_input types use speech_before_tool_call instead, and built_in_choose_not_to_respond takes neither. Omit it for those three types; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**speech_before_tool_call:** `typing.Optional[CreateToolRequestSpeechBeforeToolCall]` — For built_in_natural_conversation_ending and built_in_keypad_input tools. Whether the agent must speak before calling the tool ("required"), the model decides ("optional"), or the agent must stay silent ("suppressed"). Not used by other tool types.
    
</dd>
</dl>

<dl>
<dd>

**respond_after_sec:** `typing.Optional[float]` — For built_in_choose_not_to_respond tools. Number of seconds to wait after the tool fires before the agent speaks a follow-up if the user stays silent. When null, the agent stays silent (default). Not used by other tool types.
    
</dd>
</dl>

<dl>
<dd>

**wait_for_speech_before_tool_call:** `typing.Optional[bool]` — If true, the agent will wait to finish speaking before executing the tool. This is only available for custom_webhook and custom_websocket tools. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**forbid_speech_after_tool_call:** `typing.Optional[bool]` — When true, forbids the agent from speaking after executing the tool. Available for custom_context, custom_webhook and custom_websocket tools. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**forbid_tool_call_after_speech:** `typing.Optional[bool]` — When true, forbids the agent from calling the tool right after it has spoken. Available for custom_webhook and custom_websocket tools. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**allow_tool_chaining:** `typing.Optional[bool]` — When true, allows the agent to chain and execute other tools after executing the tool. Available for custom_context, custom_webhook and custom_websocket tools. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**wait_for_response:** `typing.Optional[bool]` — The agent doesn't typically wait for the response of async tools. When true, makes the agent wait for a response, not call other tools and inform the user of the result. Only available for async custom_webhook and custom_websocket tools, and cannot be combined with allow_tool_chaining set to true. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**uninterruptible:** `typing.Optional[bool]` — When true, caller speech cannot interrupt the assistant while the tool call is running. Available for sync custom_webhook, sync custom_websocket, and built_in_transfer_to_phone_number tools. Defaults to true for phone transfers and false for custom tools. Prevents caller interruptions during the transfer, including the preceding announcement once protection is active. Omit it for every other tool type, including built_in_transfer_to_agent; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**can_run_during_user_speech:** `typing.Optional[bool]` — When true, the agent can call the tool while the user is still speaking. Only available for custom_webhook, custom_websocket, and custom_context tools. Omit it for every other tool type, including built_in_transfer_to_agent and built_in_transfer_to_phone_number; sending it, even as false, returns a 400 error.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[str]` — The static context returned to the agent. Required for custom_context tools.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tools.<a href="src/phonic/tools/client.py">get</a>(...) -> ToolsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a tool by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tools.get(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the tool to get.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the tool. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tools.<a href="src/phonic/tools/client.py">delete</a>(...) -> ToolsDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a tool by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tools.delete(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the tool to delete.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the tool. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tools.<a href="src/phonic/tools/client.py">update</a>(...) -> ToolsUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a tool by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tools.update(
    name_or_id="nameOrId",
    project="main",
    description="Updated description for booking appointments with enhanced features",
    endpoint_headers={
        "Authorization": "Bearer updated_token456"
    },
    endpoint_timeout_ms=7000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the tool to update.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the tool. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the tool. Must be snake_case and unique within the organization.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — A description of what the tool does.
    
</dd>
</dl>

<dl>
<dd>

**execution_mode:** `typing.Optional[UpdateToolRequestExecutionMode]` — Mode of operation.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[str]` — The static context returned to the agent. Only applicable to custom_context tools.
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[UpdateToolRequestParameters]` 

The tool's parameters, either as a flat array of parameter definitions or as a raw JSON Schema object (use the object form for nested parameters). Replaces the tool's existing parameters, including the form they are stored in.
For `custom_webhook` tools: when sending an array, `location` is required for POST and defaults to `"query_string"` for GET, and `parameter_locations` must not be sent; when sending a JSON Schema object, placement is supplied in `parameter_locations`.
For `custom_websocket`, `built_in_transfer_to_phone_number`, and `built_in_transfer_to_agent` tools: `location` must not be specified.
    
</dd>
</dl>

<dl>
<dd>

**parameter_locations:** `typing.Optional[typing.Dict[str, UpdateToolRequestParameterLocationsValue]]` 

Where each top-level parameter is sent in the webhook request, as a map from parameter name to location. Only for `custom_webhook` tools whose `parameters` are a raw JSON Schema object.
Can be sent on its own to move existing parameters without resending `parameters`; entries are merged over the tool's current placement, so parameters left out keep where they were.
Every key must name a top-level parameter. For POST webhooks, every parameter needs a placement. For GET webhooks, unplaced parameters default to `"query_string"` and `"request_body"` is not allowed.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_method:** `typing.Optional[UpdateToolRequestEndpointMethod]` — HTTP method for webhook tools. When switching from POST to GET, a tool with request body parameters must also send new `parameters` (or `parameter_locations`) placing them in the query string.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_url:** `typing.Optional[str]` — URL for webhook tools. Must be a publicly routable HTTPS URL without embedded credentials. May contain `{name}` placeholders in the path or query (not the scheme, host, port, or credentials), each filled by a required parameter with location `"url_path"`.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_headers:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Headers for webhook tools. Set to null to clear existing headers. Can't include `webhook-id`, `webhook-timestamp`, `webhook-signature`, `svix-id`, `svix-timestamp`, or `svix-signature` (case-insensitive); Phonic sets these to sign requests.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_timeout_ms:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**tool_call_output_timeout_ms:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` — The E.164 formatted phone number to transfer calls to. Set to null if the agent should determine the phone number.
    
</dd>
</dl>

<dl>
<dd>

**sip:** `typing.Optional[TransferSip]` — A SIP destination to transfer calls to instead of a phone number. Setting sip clears phone_number, and setting phone_number clears sip; they cannot both be set in one update. Can be set to null to remove the SIP destination. Only applicable to built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**dtmf:** `typing.Optional[str]` — DTMF digits to send after the transfer connects (e.g., "1234"). Can be set to null to remove DTMF. Ignored when dynamic_dtmf is true.
    
</dd>
</dl>

<dl>
<dd>

**post_transfer_message:** `typing.Optional[str]` — Fixed line the agent speaks into the bridged call once the transfer connects. Can be set to null to remove the announcement. Must be null when the resulting keep_listening is false. Only applicable to built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**dynamic_dtmf:** `typing.Optional[bool]` — When true, the agent determines the DTMF digits at call time (and may choose to send none); the static dtmf is ignored.
    
</dd>
</dl>

<dl>
<dd>

**use_agent_phone_number:** `typing.Optional[bool]` — When true, Phonic will transfer the call using the agent's phone number. When false, Phonic will transfer the call using the phone number of the party to whom the agent is connected. This is only available for built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**detect_voicemail:** `typing.Optional[bool]` — When true, Phonic will listen in and tell the user if the transfer hits voicemail. This is only available for built_in_transfer_to_phone_number tools when use_agent_phone_number is true.
    
</dd>
</dl>

<dl>
<dd>

**keep_listening:** `typing.Optional[bool]` — When true, Phonic bridges the transfer and stays on the call. When false, Phonic drops out once the transfer connects, which requires the resulting use_agent_phone_number and detect_voicemail to be false and post_transfer_message to be null. Without DTMF the call is handed off with a SIP REFER; with DTMF (static or dynamic) Phonic bridges the call to send the digits and then detaches, leaving the two parties connected. Only applicable to built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**on_transfer_no_answer:** `typing.Optional[UpdateToolRequestOnTransferNoAnswer]` — What happens when the transfer target does not answer before the ring timeout. `return_to_assistant` hands control back to the agent. `keep_retrying` keeps the caller on the line and re-dials the target until it answers, the caller hangs up, or a retry cap is reached, then returns to the assistant. `keep_retrying` only applies to bridged transfers, so it cannot be used when the resulting keep_listening is false. Only applicable to built_in_transfer_to_phone_number tools.
    
</dd>
</dl>

<dl>
<dd>

**agents_to_transfer_to:** `typing.Optional[typing.List[str]]` — Array of agent names that the LLM can choose from when transferring. All agents must exist in the same project as the tool.
    
</dd>
</dl>

<dl>
<dd>

**require_speech_before_tool_call:** `typing.Optional[bool]` — When true, forces the agent to speak before executing the tool. Available for custom_webhook, custom_websocket, custom_context, built_in_transfer_to_phone_number, and built_in_transfer_to_agent tools. The built_in_natural_conversation_ending and built_in_keypad_input types use speech_before_tool_call instead, and built_in_choose_not_to_respond takes neither.
    
</dd>
</dl>

<dl>
<dd>

**speech_before_tool_call:** `typing.Optional[UpdateToolRequestSpeechBeforeToolCall]` — For built_in_natural_conversation_ending and built_in_keypad_input tools. Whether the agent must speak before calling the tool ("required"), the model decides ("optional"), or the agent must stay silent ("suppressed"). Not used by other tool types.
    
</dd>
</dl>

<dl>
<dd>

**respond_after_sec:** `typing.Optional[float]` — For built_in_choose_not_to_respond tools. Number of seconds to wait after the tool fires before the agent speaks a follow-up if the user stays silent. When null, the agent stays silent (default). Not used by other tool types.
    
</dd>
</dl>

<dl>
<dd>

**wait_for_speech_before_tool_call:** `typing.Optional[bool]` — If true, the agent will wait to finish speaking before executing the tool. This is only available for custom_webhook and custom_websocket tools.
    
</dd>
</dl>

<dl>
<dd>

**forbid_speech_after_tool_call:** `typing.Optional[bool]` — When true, forbids the agent from speaking after executing the tool. Available for custom_context, custom_webhook and custom_websocket tools.
    
</dd>
</dl>

<dl>
<dd>

**forbid_tool_call_after_speech:** `typing.Optional[bool]` — When true, forbids the agent from calling the tool right after it has spoken. Available for custom_webhook and custom_websocket tools.
    
</dd>
</dl>

<dl>
<dd>

**allow_tool_chaining:** `typing.Optional[bool]` — When true, allows the agent to chain and execute other tools after executing the tool. Available for custom_context, custom_webhook and custom_websocket tools.
    
</dd>
</dl>

<dl>
<dd>

**wait_for_response:** `typing.Optional[bool]` — The agent doesn't typically wait for the response of async tools. When true, makes the agent wait for a response, not call other tools and inform the user of the result. Only available for async custom_webhook and custom_websocket tools, and cannot be combined with allow_tool_chaining set to true.
    
</dd>
</dl>

<dl>
<dd>

**uninterruptible:** `typing.Optional[bool]` — When true, caller speech cannot interrupt the assistant while the tool call is running. Available for sync custom_webhook, sync custom_websocket, and built_in_transfer_to_phone_number tools. Omitted updates preserve the current setting. Prevents caller interruptions during the transfer, including the preceding announcement once protection is active.
    
</dd>
</dl>

<dl>
<dd>

**can_run_during_user_speech:** `typing.Optional[bool]` — When true, the agent can call the tool while the user is still speaking. Only available for custom_webhook, custom_websocket, and custom_context tools.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## McpServers
<details><summary><code>client.mcp_servers.<a href="src/phonic/mcp_servers/client.py">list</a>(...) -> McpServersListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all MCP servers in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.mcp_servers.list(
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list MCP servers for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp_servers.<a href="src/phonic/mcp_servers/client.py">create</a>(...) -> McpServersCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an MCP server in the authenticated workspace and project. Phonic connects to the server, lists its tools and saves them alongside the server, so the server must be reachable from Phonic's network. The supplied headers are sent on every request Phonic makes to the server; their values are stored encrypted and never returned. Creating the server does not attach it to an agent; add its ID to an agent's `mcp_server_ids` to make its tools available.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.mcp_servers.create(
    project="main",
    name="crm_server",
    url="https://mcp.example.com/mcp",
    headers={
        "Authorization": "Bearer token123"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the MCP server. Must be snake_case, start with a lowercase letter and be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**url:** `str` — The URL of the MCP server. Must be a publicly routable HTTPS URL without embedded credentials. Cannot be changed after creation.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to create the MCP server in.
    
</dd>
</dl>

<dl>
<dd>

**headers:** `typing.Optional[typing.Dict[str, str]]` — Headers sent on every request to the MCP server (e.g. for authentication). Header names must be unique (case-insensitive) and values cannot contain line breaks. Values are stored encrypted and never returned.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp_servers.<a href="src/phonic/mcp_servers/client.py">get</a>(...) -> McpServersGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an MCP server by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.mcp_servers.get(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the MCP server to get.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the MCP server. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp_servers.<a href="src/phonic/mcp_servers/client.py">delete</a>(...) -> McpServersDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an MCP server by name or ID and removes it from every agent's `mcp_server_ids`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.mcp_servers.delete(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the MCP server to delete.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the MCP server. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp_servers.<a href="src/phonic/mcp_servers/client.py">update</a>(...) -> McpServersUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the name and/or headers of an existing MCP server by name or ID. Providing `headers` replaces all existing headers. The URL cannot be changed; delete and re-create the server instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.mcp_servers.update(
    name_or_id="nameOrId",
    project="main",
    headers={
        "Authorization": "Bearer new_token456"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the MCP server to update.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the MCP server. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the MCP server. Must be snake_case, start with a lowercase letter and be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**headers:** `typing.Optional[typing.Dict[str, str]]` — Headers sent on every request to the MCP server. Replaces all existing headers. Header names must be unique (case-insensitive) and values cannot contain line breaks.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExternalStoragePolicies
<details><summary><code>client.external_storage_policies.<a href="src/phonic/external_storage_policies/client.py">list</a>(...) -> ExternalStoragePoliciesListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all external storage policies in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.external_storage_policies.list(
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list external storage policies for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_storage_policies.<a href="src/phonic/external_storage_policies/client.py">create</a>(...) -> ExternalStoragePoliciesCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a named external storage policy in the authenticated workspace and project, storing the supplied S3-compatible destination and credentials for later artifact delivery. Use this when the user wants agents to export conversation artifacts to a bucket they are authorized to use. Agents referencing this policy send conversation artifacts, which may contain personal data, to that external destination. Creating the policy does not attach it to an agent or export existing conversations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.external_storage_policies.create(
    project="main",
    name="conversation_archive",
    endpoint_url="https://storage.example.com",
    bucket="conversation-audio",
    region="us-east-1",
    key_prefix="phonic/conversations",
    addressing_style="auto",
    access_key_id="AKIAIOSFODNN7EXAMPLE",
    secret_access_key="wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the external storage policy. Must be snake_case, start with a lowercase letter and be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_url:** `str` — The S3-compatible endpoint URL that artifacts are uploaded to. Must be a publicly routable HTTPS URL without embedded credentials.
    
</dd>
</dl>

<dl>
<dd>

**bucket:** `str` — The bucket that artifacts are uploaded to.
    
</dd>
</dl>

<dl>
<dd>

**access_key_id:** `str` — Access key ID used to authenticate with the endpoint. Stored encrypted and never returned.
    
</dd>
</dl>

<dl>
<dd>

**secret_access_key:** `str` — Secret access key used to authenticate with the endpoint. Stored encrypted and never returned.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to create the external storage policy in.
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[str]` — The region of the bucket. Set to `null` when the endpoint doesn't require a region.
    
</dd>
</dl>

<dl>
<dd>

**key_prefix:** `typing.Optional[str]` — Prefix prepended to every object key.
    
</dd>
</dl>

<dl>
<dd>

**addressing_style:** `typing.Optional[CreateExternalStoragePolicyRequestAddressingStyle]` — How bucket names are addressed in requests to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_storage_policies.<a href="src/phonic/external_storage_policies/client.py">get</a>(...) -> ExternalStoragePoliciesGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an external storage policy by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.external_storage_policies.get(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the external storage policy to get.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the external storage policy. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_storage_policies.<a href="src/phonic/external_storage_policies/client.py">delete</a>(...) -> ExternalStoragePoliciesDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an external storage policy by name or ID. The policy must not be referenced by any agent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.external_storage_policies.delete(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the external storage policy to delete.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the external storage policy. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_storage_policies.<a href="src/phonic/external_storage_policies/client.py">update</a>(...) -> ExternalStoragePoliciesUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the supplied fields of an existing external storage policy by name or ID in the authenticated workspace and project. Use this to change the artifact destination or rotate its credentials. Changes affect subsequent artifact delivery for agents referencing the policy; changing the endpoint or bucket can send conversation artifacts, which may contain personal data, to a different external destination. Confirm the intended destination before updating. Rotate credentials by providing both `access_key_id` and `secret_access_key`. This operation does not move or delete artifacts already delivered.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.external_storage_policies.update(
    name_or_id="nameOrId",
    project="main",
    bucket="conversation-audio-archive",
    key_prefix="phonic/archive",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the external storage policy to update.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the external storage policy. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the external storage policy. Must be snake_case, start with a lowercase letter and be unique within the project.
    
</dd>
</dl>

<dl>
<dd>

**endpoint_url:** `typing.Optional[str]` — The S3-compatible endpoint URL that artifacts are uploaded to. Must be a publicly routable HTTPS URL without embedded credentials.
    
</dd>
</dl>

<dl>
<dd>

**bucket:** `typing.Optional[str]` — The bucket that artifacts are uploaded to.
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[str]` — The region of the bucket. Set to `null` when the endpoint doesn't require a region.
    
</dd>
</dl>

<dl>
<dd>

**key_prefix:** `typing.Optional[str]` — Prefix prepended to every object key.
    
</dd>
</dl>

<dl>
<dd>

**addressing_style:** `typing.Optional[UpdateExternalStoragePolicyRequestAddressingStyle]` — How bucket names are addressed in requests to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**access_key_id:** `typing.Optional[str]` — Access key ID used to authenticate with the endpoint. Must be provided together with `secret_access_key`.
    
</dd>
</dl>

<dl>
<dd>

**secret_access_key:** `typing.Optional[str]` — Secret access key used to authenticate with the endpoint. Must be provided together with `access_key_id`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExtractionSchemas
<details><summary><code>client.extraction_schemas.<a href="src/phonic/extraction_schemas/client.py">list</a>(...) -> ExtractionSchemasListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all extraction schemas in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.extraction_schemas.list(
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list extraction schemas for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.extraction_schemas.<a href="src/phonic/extraction_schemas/client.py">create</a>(...) -> ExtractionSchemasCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new extraction schema in a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ExtractionField
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.extraction_schemas.create(
    project="main",
    name="Appointment details",
    prompt="Dates should be in `9 Apr 2025` format. Prices should be in $150.00 format.",
    fields=[
        ExtractionField(
            name="Date",
            type="string",
            description="The date of the appointment",
        ),
        ExtractionField(
            name="Copay",
            type="string",
            description="Amount of money the patient pays for the appointment",
        ),
        ExtractionField(
            name="Confirmed as booked",
            type="bool",
            description="Is the appointment confirmed as booked?",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — A name for the extraction schema.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` — Instructions for how to extract data from conversations.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.List[ExtractionField]` — Array of field definitions.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to create the extraction schema in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.extraction_schemas.<a href="src/phonic/extraction_schemas/client.py">get</a>(...) -> ExtractionSchemasGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an extraction schema by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.extraction_schemas.get(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the extraction schema to get.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the extraction schema. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.extraction_schemas.<a href="src/phonic/extraction_schemas/client.py">delete</a>(...) -> ExtractionSchemasDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an extraction schema by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.extraction_schemas.delete(
    name_or_id="nameOrId",
    project="main",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the extraction schema to delete.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the extraction schema. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.extraction_schemas.<a href="src/phonic/extraction_schemas/client.py">update</a>(...) -> ExtractionSchemasUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an extraction schema by name or ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ExtractionField
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.extraction_schemas.update(
    name_or_id="nameOrId",
    project="main",
    name="Updated appointment details",
    prompt="Updated extraction instructions. Dates should be in `9 Apr 2025` format.",
    fields=[
        ExtractionField(
            name="Date",
            type="string",
            description="The date of the appointment",
        ),
        ExtractionField(
            name="Time",
            type="string",
            description="The time of the appointment",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the extraction schema to update.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project containing the extraction schema. Only used when `nameOrId` is a name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — A name for the extraction schema.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` — Instructions for how to extract data from conversations.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[typing.List[ExtractionField]]` — Array of field definitions.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Voices
<details><summary><code>client.voices.<a href="src/phonic/voices/client.py">list</a>(...) -> VoicesListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all available voices.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.voices.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `typing.Optional[typing.Literal]` — Ignored. This parameter is deprecated and can be omitted.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.voices.<a href="src/phonic/voices/client.py">get</a>(...) -> VoicesGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a voice by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.voices.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the voice to get.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.voices.<a href="src/phonic/voices/client.py">preview</a>(...) -> TtsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates speech audio for the provided text and returns it as a single base64-encoded string.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.voices.preview(
    text="Thanks for calling Phonic. How can I help?",
    voice_id="grant",
    output_format="pcm_16000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `StreamTtsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Workspace
<details><summary><code>client.workspace.<a href="src/phonic/workspace/client.py">get</a>() -> WorkspaceGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns information about the workspace. An API key must have workspace access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.workspace.get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspace.<a href="src/phonic/workspace/client.py">update</a>(...) -> WorkspaceUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the workspace. An API key must have workspace access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.workspace.update(
    logo_url="https://example.com/logo.png",
    invite_link_allowed_domains=[
        "example.com"
    ],
    ip_allowlist=[
        "203.0.113.0/24"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**logo_url:** `typing.Optional[str]` — URL of the workspace logo. Must be an https URL ending in .png or .svg, or null to clear it.
    
</dd>
</dl>

<dl>
<dd>

**invite_link_allowed_domains:** `typing.Optional[typing.List[str]]` — Email domains allowed to join the workspace via invite link.
    
</dd>
</dl>

<dl>
<dd>

**ip_allowlist:** `typing.Optional[typing.List[str]]` — IP addresses or CIDR ranges allowed to access the workspace.
    
</dd>
</dl>

<dl>
<dd>

**alerts:** `typing.Optional[UpdateWorkspaceRequestAlerts]` — Alert recipients to update, keyed by alert type. Alert types omitted from this object keep their stored recipients.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspace.<a href="src/phonic/workspace/client.py">get_request_signing_secret</a>() -> RequestSigningSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's request signing secret. Phonic signs the
requests it sends to configuration endpoints and webhook tools with
this secret using the Standard Webhooks scheme (`webhook-id`,
`webhook-timestamp` and `webhook-signature` headers), so you can
verify they came from Phonic.

Requires an API key with workspace access and no project
restriction, or an access token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.workspace.get_request_signing_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspace.<a href="src/phonic/workspace/client.py">rotate_request_signing_secret</a>() -> RequestSigningSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new request signing secret for the workspace and returns
it. The previous secret stops working immediately, so requests signed
with it no longer verify.

Requires an API key with workspace access and no project
restriction, or an access token with the `*:manage` permission.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.workspace.rotate_request_signing_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApiKeys
<details><summary><code>client.api_keys.<a href="src/phonic/api_keys/client.py">create</a>(...) -> CreateApiKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new API key in the workspace.

Requires an API key with workspace access, or an access token. The new
key's `scope` must be within the caller's scope. Omit `scope` and an
API key copies its own scope onto the new key. An access token that
omits `scope` creates a key with access to every project and to
workspace management.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ApiKeyScope
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.api_keys.create(
    name="billing-key",
    scope=ApiKeyScope(
        workspace_access=False,
        project_access="selected",
        project_ids=[
            "proj_ad0334f1-2487-4155-9df3-abd8129b29ad"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — A name to identify the API key. Required, and unique within the workspace.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[ApiKeyScope]` 

Access granted to the new key. Must be within the caller's own
scope. Omit it and an API key copies its own scope onto the new
key.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/phonic/api_keys/client.py">delete</a>(...) -> ApiKeysDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an API key.

Requires an API key with workspace access, or an access token. The
caller can delete a key only when that key's scope is within the
caller's scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.api_keys.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the API key to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/phonic/api_keys/client.py">update</a>(...) -> ApiKeysUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an API key's name, scope, or both. Send at least one of `name`
and `scope`.

Requires an API key with workspace access, or an access token. The
caller can update a key only when that key's current scope is within
the caller's scope, and a new `scope` must also be within the caller's
scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ApiKeyScope
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.api_keys.update(
    id="id",
    name="billing-key",
    scope=ApiKeyScope(
        workspace_access=False,
        project_access="selected",
        project_ids=[
            "proj_ad0334f1-2487-4155-9df3-abd8129b29ad"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the API key to update.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The new name for the API key. Unique within the workspace.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[ApiKeyScope]` 

Replaces the key's scope. Must be within the caller's own scope.
The caller can change a key only when that key's current scope is
also within the caller's scope.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/phonic/api_keys/client.py">rotate</a>(...) -> ApiKeyWithSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rotates an API key, generating a new secret and invalidating the old
one. The new key keeps the previous key's name and scope.

Requires an API key with workspace access, or an access token. The
caller can rotate a key only when that key's scope is within the
caller's scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.api_keys.rotate(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the API key to rotate.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Webhooks
<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">list</a>() -> WebhooksListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's webhooks, newest first.

Requires workspace access. An API key restricted to selected projects
only sees webhooks whose projects are all within its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">create</a>(...) -> CreateWebhookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a webhook that sends the chosen events for the chosen projects
to `endpoint_url`. The response includes the webhook's signing secret.

Requires an API key with workspace access, or an access token. An API
key restricted to selected projects can only use projects within its
scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.create(
    endpoint_url="https://example.com/phonic/webhooks",
    events=[
        "conversation.ended",
        "conversation.analysis"
    ],
    project_ids=[
        "proj_ad0334f1-2487-4155-9df3-abd8129b29ad"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_url:** `str` 

The URL that receives the webhook's requests. Must be a publicly
routable HTTPS URL without embedded credentials, and unique within
the workspace. It cannot be changed later.
    
</dd>
</dl>

<dl>
<dd>

**events:** `typing.List[WebhookEvent]` — The events to send to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.List[str]` — The projects whose events are sent to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">get</a>(...) -> WebhooksGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a webhook.

Requires workspace access. An API key restricted to selected projects
can only get a webhook whose projects are all within its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the webhook.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">delete</a>(...) -> WebhooksDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a webhook.

Requires an API key with workspace access, or an access token. An API
key restricted to selected projects can only delete a webhook whose
projects are all within its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the webhook to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">update</a>(...) -> WebhooksUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a webhook's events, projects, or both. The endpoint URL cannot
be changed; create a new webhook instead.

Requires an API key with workspace access, or an access token. An API
key restricted to selected projects can only update a webhook whose
current and new projects are all within its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.update(
    id="id",
    events=[
        "conversation.ended",
        "conversation.transferred"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the webhook to update.
    
</dd>
</dl>

<dl>
<dd>

**events:** `typing.Optional[typing.List[WebhookEvent]]` — Replaces the events sent to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.List[str]]` — Replaces the projects whose events are sent to the endpoint.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/phonic/webhooks/client.py">get_secret</a>(...) -> WebhooksGetSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the secret used to sign the webhook's requests.

Requires an API key with workspace access, or an access token. An API
key restricted to selected projects can only get the secret of a
webhook whose projects are all within its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.webhooks.get_secret(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the webhook.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Watermark
<details><summary><code>client.watermark.<a href="src/phonic/watermark/client.py">detect</a>(...) -> WatermarkDetectionResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks whether an audio or video file contains Phonic's inaudible
watermark. Agents embed the watermark in the audio they generate when
`enable_watermarking` is `true`.

Send the file as the raw request body with a `Content-Length` header.
Files can be up to 100 MB, about 35 minutes of 24 kHz mono WAV. A long
recording can take a few minutes to check.

Limited to 1 request per second per workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.watermark.detect(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ConversationItems
<details><summary><code>client.conversation_items.<a href="src/phonic/conversation_items/client.py">replay</a>(...) -> ReplayConversationItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the alternative response(s) the assistant would have
produced for this conversation turn given changes to the system prompt or model.

Only assistant items from ended conversations can be replayed. Omit the
request body to use the original prompt and model. Set `model` to compare
the same turn on another model available to your workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversation_items.replay(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation item to replay.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[ReplayConversationItemRequestModel]` — Optional model override for this replay. Omit it to use the original model. Select a model available to your workspace. Phonic 0.5 (phonic-0.5) is deprecated and remains available only to customers who used it before Phonic 1 launched. The conversation's saved intelligence level is retained.
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` — The system prompt to use when generating replay responses. Use this to test prompt changes against this conversation turn. Omit it to replay the turn with the system prompt it originally ran with.
    
</dd>
</dl>

<dl>
<dd>

**num_responses:** `typing.Optional[int]` — Number of alternative responses to generate. To sample several responses for the same turn, send one request with a larger `num_responses` instead of repeating the request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Conversations
<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">list</a>(...) -> ConversationsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns conversations with optional filtering. Each item is the full conversation object returned by [Get conversation](/api-reference/conversations/get), including transcripts, `system_prompt` and `items`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `typing.Optional[str]` — The name of the project to list conversations for.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — Filter by external ID to get a specific conversation.
    
</dd>
</dl>

<dl>
<dd>

**duration_min:** `typing.Optional[int]` — Minimum duration in seconds.
    
</dd>
</dl>

<dl>
<dd>

**duration_max:** `typing.Optional[int]` — Maximum duration in seconds.
    
</dd>
</dl>

<dl>
<dd>

**started_at_min:** `typing.Optional[str]` — Only return conversations that started at or after this time. Accepts a UTC date (`2025-04-17`) or a UTC date-time with milliseconds (`2025-04-17T02:48:52.708Z`). UTC offsets are not supported.
    
</dd>
</dl>

<dl>
<dd>

**started_at_max:** `typing.Optional[str]` — Only return conversations that started at or before this time. Accepts a UTC date (`2025-04-17`, meaning midnight at the start of that day) or a UTC date-time with milliseconds (`2025-04-17T02:48:52.708Z`). UTC offsets are not supported.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Cursor for backward pagination. Use a conversation ID from `pagination.prev_cursor` to fetch the previous page of conversations. Cannot be used with `after`.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — Cursor for forward pagination. Use a conversation ID from `pagination.next_cursor` to fetch the next page of conversations. Cannot be used with `before`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of conversations to return per page.
    
</dd>
</dl>

<dl>
<dd>

**audio_container:** `typing.Optional[ConversationsListRequestAudioContainer]` — Format of the presigned `audio_url` in each conversation in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">get</a>(...) -> ConversationsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a conversation by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to get.
    
</dd>
</dl>

<dl>
<dd>

**audio_container:** `typing.Optional[ConversationsGetRequestAudioContainer]` — Format of the presigned `audio_url` in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">delete</a>(...) -> ConversationsDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a conversation, scheduling its transcripts and audio recordings for deletion. The conversation must have ended.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">cancel</a>(...) -> ConversationsCancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels an active conversation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.cancel(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to cancel.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">control</a>(...) -> ConversationsControlResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a control message into an active conversation — the same five control
messages supported on the STS WebSocket (`add_system_message`, `generate_reply`,
`say`, `update_system_prompt`, and `update_tools_subset`). Works for WebSocket,
phone, and SIP calls alike.

The endpoint waits up to 5 seconds for the running call to apply or reject the
message.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.control(
    id="id",
    request={
        "type": "add_system_message",
        "system_message": "The customer\'s order #4821 has just shipped."
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the active conversation to send the control message to.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ConversationControlMessage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">get_analysis</a>(...) -> ConversationsGetAnalysisResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an analysis of the specified conversation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.get_analysis(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to analyze.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">list_extractions</a>(...) -> ConversationsListExtractionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all extractions for a conversation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.list_extractions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to get extractions for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">extract_data</a>(...) -> ConversationsExtractDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Extracts data from a conversation using a schema.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.extract_data(
    id="id",
    schema_id="conv_extract_schema_6458e4ac-533c-4bdf-8e6d-c2f06f87fd5c",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to extract data from.
    
</dd>
</dl>

<dl>
<dd>

**schema_id:** `str` — ID of the extraction schema to use.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">list_evaluations</a>(...) -> ConversationsListEvaluationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all evaluations for a conversation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.list_evaluations(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to get evaluations for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">evaluate</a>(...) -> ConversationsEvaluateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Evaluates a conversation using an evaluation prompt.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.evaluate(
    id="id",
    prompt_id="conv_eval_prompt_d7cfe45d-35db-4ef6-a254-81ab1da76ce0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to evaluate.
    
</dd>
</dl>

<dl>
<dd>

**prompt_id:** `str` — ID of the evaluation prompt to use.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">outbound_call</a>(...) -> ConversationsOutboundCallResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiates a call to a given phone number using Phonic's Twilio account. To call from your own phone number, use the [SIP outbound call](/api-reference/conversations/sip_outbound_call) endpoint (`/conversations/sip/outbound_call`) as described in the [SIP trunk guide](/docs/phone-numbers/using_custom_phone_numbers).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, OutboundCallConfig, OutboundCallConfigPronunciationDictionaryItem
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.outbound_call(
    to_phone_number="+19189397081",
    config=OutboundCallConfig(
        agent="support-agent",
        welcome_message="Hi {{customer_name}}. How can I help you today?",
        system_prompt="You are an expert in {{subject}}. Be friendly, helpful and concise.",
        template_variables={
            "customer_name": "David",
            "subject": "Chess"
        },
        voice_id="sabrina",
        generate_no_input_poke_text=True,
        no_input_poke_sec=30,
        no_input_end_conversation_sec=180,
        default_language="en",
        additional_languages=[
            "es"
        ],
        multilingual_mode="request",
        push_to_talk=False,
        boosted_keywords=[
            "Load ID",
            "dispatch"
        ],
        pronunciation_dictionary=[
            OutboundCallConfigPronunciationDictionaryItem(
                word="Phuket",
                pronunciation="Poo-ket",
            )
        ],
        min_words_to_interrupt=1,
        turn_taking="standard",
        max_conversation_duration_sec=7200,
        detect_voicemail_tone=True,
        input_modality="speech",
        output_modality="speech",
        welcome_message_delay_ms=0,
        tools=[
            "keypad_input"
        ],
    ),
    dry_run=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**to_phone_number:** `str` — The phone number to call in E.164 format.
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[OutboundCallConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**dry_run:** `typing.Optional[bool]` — If true, validates the outbound call setup without placing a call. Returns HTTP 200 with `conversation_id` set to null.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">sip_outbound_call</a>(...) -> ConversationsSipOutboundCallResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Places an outbound voice-agent phone call through the user's SIP trunk using the supplied SIP credentials, caller ID, destination phone number, and conversation configuration. Use only when the user requests a call to that recipient and is authorized to use the trunk and caller ID. With `dry_run` omitted or false, this contacts the recipient and may incur telephony charges; repeating a successful request may place another call. Set `dry_run` to true to validate setup without placing a call. A dry run does not verify that the recipient can be reached or test call audio.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.sip_outbound_call(
    sip_address="X-Sip-Address",
    from_phone_number="from_phone_number",
    to_phone_number="to_phone_number",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sip_address:** `str` — SIP address of the user's SIP trunk. Required.
    
</dd>
</dl>

<dl>
<dd>

**from_phone_number:** `str` — Caller ID phone number in E.164 format.
    
</dd>
</dl>

<dl>
<dd>

**to_phone_number:** `str` — Destination phone number in E.164 format.
    
</dd>
</dl>

<dl>
<dd>

**sip_auth_username:** `typing.Optional[str]` — SIP auth username, if your provider requires it.
    
</dd>
</dl>

<dl>
<dd>

**sip_auth_password:** `typing.Optional[str]` — SIP auth password, if your provider requires it.
    
</dd>
</dl>

<dl>
<dd>

**from_display_name:** `typing.Optional[str]` — Display name for the caller ID (the SIP `From` header) on this call. Sent only when non-empty. Whether it reaches the callee depends on your SIP carrier - carriers that forward the `From` display name (e.g. Telnyx) present it, while others (e.g. Twilio) drop it or override it with a CNAM lookup.
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[OutboundCallConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**dry_run:** `typing.Optional[bool]` — If true, validates the outbound call setup without placing a call. Returns HTTP 200 with `conversation_id` and `twilio_call_sid` set to null.
    
</dd>
</dl>

<dl>
<dd>

**sip:** `typing.Optional[ConversationsSipOutboundCallRequestSip]` — SIP trunk settings for the outbound trunk created for this call.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.conversations.<a href="src/phonic/conversations/client.py">replay</a>(...) -> ConversationsReplayResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replays an ended conversation by re-running its recorded audio through an
agent. Requires API key or access token authentication. The conversation must
have audio recordings available and an associated agent (or one specified in
the request body).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.conversations.replay(
    id="id",
    agent="support-agent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the conversation to replay.
    
</dd>
</dl>

<dl>
<dd>

**agent:** `typing.Optional[str]` — Name of the agent to replay the conversation with. Defaults to the agent originally associated with the conversation.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Auth
<details><summary><code>client.auth.<a href="src/phonic/auth/client.py">create_session_token</a>(...) -> AuthCreateSessionTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a short-lived session token that can be used to authenticate WebSocket connections. Session tokens are useful for client-side applications where you don't want to expose your API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.auth.create_session_token(
    ttl_seconds=300,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ttl_seconds:** `typing.Optional[int]` — Time-to-live for the session token in seconds.
    
</dd>
</dl>

<dl>
<dd>

**conversation_ids:** `typing.Optional[typing.List[str]]` — Restricts the token to these conversations. A restricted token can read only their live audio and transcript, and cannot open the STS WebSocket or create an STS session. Omit it and the token can read any live conversation in the org. Pass it whenever the token will reach an end user's browser.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/phonic/auth/client.py">create_conversation_token</a>(...) -> AuthCreateConversationTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a short-lived conversation token scoped to a specific agent. Conversation tokens are useful for client-side applications that start a conversation with a single agent without exposing your API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.auth.create_conversation_token(
    agent_id="agent_12cf6e88-c254-4d3e-a149-a7f1bdd22783",
    ttl_seconds=30,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_id:** `str` — ID of the agent the conversation token is scoped to.
    
</dd>
</dl>

<dl>
<dd>

**ttl_seconds:** `typing.Optional[int]` — Time-to-live for the conversation token in seconds.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tts
<details><summary><code>client.tts.<a href="src/phonic/tts/client.py">stream</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams generated speech audio for the provided text.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.tts.stream(
    text="x",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `StreamTtsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Projects
<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">list</a>() -> ProjectsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the projects in the workspace. An API key limited to selected
projects receives only those projects.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">create</a>(...) -> ProjectsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new project in the workspace. An API key must have workspace access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.create(
    name="customer-support",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the project. Can only contain lowercase letters, numbers and hyphens. Must be unique within the workspace.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">get</a>(...) -> ProjectsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a project by name or ID. An API key can read a project only when that project is in its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.get(
    name_or_id="nameOrId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the project to get.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">delete</a>(...) -> ProjectsDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a project by name or ID. An API key can delete a project only when that project is in its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.delete(
    name_or_id="nameOrId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the project to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">update</a>(...) -> ProjectsUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a project by name or ID. An API key can update a project only when that project is in its scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.update(
    name_or_id="nameOrId",
    name="updated-customer-support",
    default_agent="another-agent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name_or_id:** `str` — The name or the ID of the project to update.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the project. Can only contain lowercase letters, numbers and hyphens. Must be unique within the workspace.
    
</dd>
</dl>

<dl>
<dd>

**default_agent:** `typing.Optional[str]` — The name of the new project's default agent. Set to `null` to remove the default agent.
    
</dd>
</dl>

<dl>
<dd>

**max_active_conversations:** `typing.Optional[int]` — Maximum number of concurrent conversations allowed for this project. When `null`, the workspace `max_active_conversations` limit is used.
    
</dd>
</dl>

<dl>
<dd>

**max_conversation_starts_per_minute:** `typing.Optional[int]` — Maximum number of conversations that can start per minute in this project. When `null`, the workspace limit is used. Cannot exceed the workspace limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">list_eval_prompts</a>(...) -> ProjectsListEvalPromptsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all conversation evaluation prompts for a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.list_eval_prompts(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">create_eval_prompt</a>(...) -> ProjectsCreateEvalPromptResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new conversation evaluation prompt for a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.create_eval_prompt(
    id="id",
    name="test_prompt",
    prompt="The assistant used the word chocolate in the conversation",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — A useful name for referring to this prompt.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` — Actual evaluation prompt text to evaluate conversations with.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/phonic/projects/client.py">list_evals</a>(...) -> ProjectsListEvalsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all conversation evaluation results for a project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.projects.list_evals(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Responses
<details><summary><code>client.responses.<a href="src/phonic/responses/client.py">create</a>(...) -> GenerateResponsesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates one or more alternative assistant responses for a conversation
you supply inline to simulate Phonic agent behavior.

This endpoint is stateless, so it does not create a new conversation or
store anything. The request carries the system prompt, a conversation so
far as `input`, and the tools the assistant may call.

There are two different types of tool configurations:

- `tool_definitions`: defined inline. Typically if you use LiveKit, this
  is where you can pass in your tool definitions.
- `tools`: tools that already exist in Phonic, in the same shape as the
  STS WebSocket `config` message. Built-in tools such as
  `choose_not_to_respond` are passed by their built-in name or as a
  `{type: "built_in", name, tool_config}` object. The only tools stored in
  `project` that can be referenced by name are transfer tools (transfer to
  phone number and transfer to agent). Stored built-in tool instances
  (such as a saved choose not to respond, natural conversation ending or
  keypad input tool) cannot be referenced by their saved name; pass the
  built-in itself instead. Your context, webhook, MCP and WebSocket tools
  cannot be referenced here yet; define those inline as `tool_definitions`.

Each item in `input` is a user message, an assistant message (with
optional `tool_calls` or an `action`), or a `tool_call_output`. Every
assistant tool call must be followed immediately by the
`tool_call_output` item that carries its result.

A tool referenced in `tools` resolves to an `action` on the generated
response rather than a tool call - the event a live conversation would
have emitted, without the effect actually being carried out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from phonic import Phonic, ResponsesUserMessage, ResponsesToolDefinition, ResponsesToolParameters
from phonic.environment import PhonicEnvironment

client = Phonic(
    api_key="<token>",
    environment=PhonicEnvironment.DEFAULT,
)

client.responses.create(
    system_prompt="You help callers find a pizza shop. Be friendly and concise.",
    voice_id="sabrina",
    default_language="en",
    additional_languages=[
        "es"
    ],
    input=[
        ResponsesUserMessage(
            role="user",
            text="Where should I get pizza near Union Square?",
        )
    ],
    tool_definitions=[
        ResponsesToolDefinition(
            name="search_pizza_shop_recs",
            description="Search for pizza shop recommendations.",
            parameters=ResponsesToolParameters(
                type="object",
                properties={
                    "location": {"type": "string", "description": "The neighborhood to search in."}
                },
            ),
        )
    ],
    model="phonic-1",
    num_responses=2,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**system_prompt:** `str` — The system prompt the assistant should follow.
    
</dd>
</dl>

<dl>
<dd>

**input:** `typing.List[ResponsesInputItem]` — The conversation so far, in order. Must contain at least one item.
    
</dd>
</dl>

<dl>
<dd>

**voice_id:** `typing.Optional[str]` — ID of the voice the assistant would speak with. It shapes how the responses are worded.
    
</dd>
</dl>

<dl>
<dd>

**default_language:** `typing.Optional[LanguageCode]` — ISO 639-1 language code that sets the assistant's default language to recognize and speak.
    
</dd>
</dl>

<dl>
<dd>

**additional_languages:** `typing.Optional[typing.List[LanguageCode]]` — Array of additional ISO 639-1 language codes that the assistant should be able to recognize and speak. Should not include `default_language`.
    
</dd>
</dl>

<dl>
<dd>

**tool_definitions:** `typing.Optional[typing.List[ResponsesToolDefinition]]` — Tools defined inline for this request only. Typically if you use LiveKit, this is where you can pass in your tool definitions. Names must be unique, must not repeat a name in `tools`, and cannot be one of the names Phonic reserves for its built-in tools.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — Name of the project the tools referenced by name in `tools` belong to. Required whenever `tools` names a tool stored in your workspace; built-in tools can be referenced without it.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[ResponsesTool]]` — Tools the assistant may call that already exist - a built-in tool, passed by its built-in name or as a `built_in` object, or a transfer tool stored in `project`, referenced by name. Names must be unique and must not repeat a name in `tool_definitions`. Stored tools that are not transfer tools cannot be referenced by name here yet. For a stored built-in tool instance, pass the built-in itself (for example `choose_not_to_respond`, or a `built_in` object with its `tool_config`); define other stored tools inline as `tool_definitions` instead.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[GenerateResponsesRequestModel]` — The Phonic speech-to-speech model to generate with. `phonic-latest` uses the newest Phonic model and `phonic-1-latest` the newest Phonic 1 model, so an agent on one moves to new models as they ship. Omit it to use the current default model.
    
</dd>
</dl>

<dl>
<dd>

**phonic_model:** `typing.Optional[GenerateResponsesRequestPhonicModel]` — The Phonic speech-to-speech model to generate with. This field is deprecated. Use `model` instead.
    
</dd>
</dl>

<dl>
<dd>

**intelligence_level:** `typing.Optional[GenerateResponsesRequestIntelligenceLevel]` — The intelligence level of the assistant. `high` uses a more capable model for more complex reasoning, while `standard` is optimized for lower latency.
    
</dd>
</dl>

<dl>
<dd>

**num_responses:** `typing.Optional[int]` — Number of alternative responses to generate. To sample several responses for the same input, send one request with a larger `num_responses` instead of repeating the request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

