from telegram.src.application.ports.assistant import (
    AssistantPort,
    AssistantReply,
    AssistantUnavailableError,
    ConversationNotFoundError,
)
from telegram.src.application.ports.chat_channel import (
    ChatChannelPort,
    IncomingMessage,
    ReceivedBatch,
)
from telegram.src.application.services.conversation_service import (
    NEW_CONVERSATION,
    ONLY_TEXT,
    UNAVAILABLE,
    WELCOME,
    TelegramConversationService,
)

OWNER = 1001


class FakeChannel(ChatChannelPort):
    def __init__(self):
        self.sent: list[tuple[int, str, str | None]] = []
        self.typing = 0

    async def receive(self, offset, timeout_seconds):
        return ReceivedBatch(next_offset=offset)

    async def send(self, chat_id, plain, html=None):
        self.sent.append((chat_id, plain, html))

    async def show_typing(self, chat_id):
        self.typing += 1


class FakeAssistant(AssistantPort):
    def __init__(self, replies=None, fail_with=None):
        self.calls: list[tuple[str, str | None]] = []
        self._replies = list(replies or [])
        self._fail_with = list(fail_with or [])

    async def reply(self, message, conversation_id):
        self.calls.append((message, conversation_id))
        if self._fail_with:
            raise self._fail_with.pop(0)
        return self._replies.pop(0)


def _service(assistant, channel=None):
    channel = channel or FakeChannel()
    return TelegramConversationService(channel, assistant, frozenset({OWNER}), typing_interval=0.01), channel


def _msg(text, user_id=OWNER, chat_id=5):
    return IncomingMessage(chat_id=chat_id, user_id=user_id, text=text)


async def test_un_desconocido_recibe_su_id_y_no_llega_al_asistente():
    assistant = FakeAssistant()
    service, channel = _service(assistant)

    await service.handle(_msg("hola", user_id=777))

    assert assistant.calls == []
    assert "777" in channel.sent[0][1]


async def test_la_conversacion_continua_entre_mensajes():
    assistant = FakeAssistant(replies=[
        AssistantReply(conversation_id="c-1", text="Primera"),
        AssistantReply(conversation_id="c-1", text="Segunda"),
    ])
    service, channel = _service(assistant)

    await service.handle(_msg("uno"))
    await service.handle(_msg("dos"))

    assert assistant.calls == [("uno", None), ("dos", "c-1")]
    assert [plain for _, plain, _ in channel.sent] == ["Primera", "Segunda"]


async def test_nueva_cierra_la_conversacion():
    assistant = FakeAssistant(replies=[
        AssistantReply(conversation_id="c-1", text="a"),
        AssistantReply(conversation_id="c-2", text="b"),
    ])
    service, channel = _service(assistant)

    await service.handle(_msg("uno"))
    await service.handle(_msg("/nueva"))
    await service.handle(_msg("dos"))

    assert assistant.calls[1] == ("dos", None)
    assert channel.sent[1][1] == NEW_CONVERSATION


async def test_si_agents_olvido_la_conversacion_se_abre_otra_sin_avisar():
    assistant = FakeAssistant(
        replies=[AssistantReply(conversation_id="c-1", text="a"),
                 AssistantReply(conversation_id="c-2", text="b")],
    )
    service, channel = _service(assistant)
    await service.handle(_msg("uno"))

    assistant._fail_with = [ConversationNotFoundError("c-1")]
    await service.handle(_msg("dos"))

    assert assistant.calls[1:] == [("dos", "c-1"), ("dos", None)]
    assert channel.sent[-1][1] == "b"


async def test_respuesta_con_fuentes_en_html():
    assistant = FakeAssistant(replies=[AssistantReply(
        conversation_id="c-1", text="Entregas el **protocolo**.",
        sources=[{"kind": "memory", "node_id": "n1", "title": "TT1"}],
    )])
    service, channel = _service(assistant)

    await service.handle(_msg("¿qué entrego?"))

    _, plain, html = channel.sent[0]
    assert "Fuentes" in plain
    assert html == "Entregas el <b>protocolo</b>.\n\n<b>Fuentes</b>\n• TT1"


async def test_comandos_y_mensajes_sin_texto():
    assistant = FakeAssistant()
    service, channel = _service(assistant)

    await service.handle(_msg("/start"))
    await service.handle(_msg("/ayuda@mindos_bot"))
    await service.handle(_msg(None))

    assert [plain for _, plain, _ in channel.sent] == [WELCOME, WELCOME, ONLY_TEXT]
    assert assistant.calls == []


async def test_mindos_caido_avisa_y_no_revienta():
    assistant = FakeAssistant(fail_with=[AssistantUnavailableError("ConnectError")])
    service, channel = _service(assistant)

    await service.handle(_msg("hola"))

    assert channel.sent == [(5, UNAVAILABLE, None)]


async def test_un_error_inesperado_no_se_propaga():
    assistant = FakeAssistant(fail_with=[RuntimeError("boom")])
    service, _ = _service(assistant)

    await service.handle(_msg("hola"))  # no lanza
