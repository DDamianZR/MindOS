from telegram.src.application.ports.assistant import (
    AssistantPort,
    AssistantReply,
    AssistantUnavailableError,
    ConversationNotFoundError,
)
from telegram.src.application.ports.chat_channel import (
    AudioAttachment,
    ChatChannelPort,
    IncomingMessage,
    ReceivedBatch,
)
from telegram.src.application.ports.transcriber import TranscriberPort, TranscriptionError
from telegram.src.application.services.conversation_service import (
    AUDIO_EMPTY,
    AUDIO_FAILED,
    AUDIO_TOO_LONG,
    NEW_CONVERSATION,
    NO_AUDIO,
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

    async def download(self, file_id):
        return b"OggS-" + file_id.encode()


class FakeAssistant(AssistantPort):
    def __init__(self, replies=None, fail_with=None):
        self.calls: list[tuple[str, str | None]] = []
        self.participants: list[str | None] = []
        self._replies = list(replies or [])
        self._fail_with = list(fail_with or [])

    async def reply(self, message, conversation_id, participant=None):
        self.calls.append((message, conversation_id))
        self.participants.append(participant)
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


async def test_el_nombre_de_quien_escribe_viaja_al_asistente():
    assistant = FakeAssistant(replies=[AssistantReply(conversation_id="c-1", text="Hola")])
    service, _ = _service(assistant)

    await service.handle(IncomingMessage(chat_id=5, user_id=OWNER, text="hola", first_name="Diego"))

    assert assistant.participants == ["Diego"]


class FakeTranscriber(TranscriberPort):
    def __init__(self, text="", fail=False):
        self.calls: list[tuple[bytes, str]] = []
        self._text = text
        self._fail = fail

    async def transcribe(self, audio, mime_type):
        self.calls.append((audio, mime_type))
        if self._fail:
            raise TranscriptionError("caído")
        return self._text


def _voice(duration=5, caption=None):
    return IncomingMessage(
        chat_id=5, user_id=OWNER, text=caption, first_name="Diego",
        audio=AudioAttachment(file_id="voz-1", mime_type="audio/ogg", duration_seconds=duration),
    )


def _voice_service(transcriber, replies=None):
    assistant = FakeAssistant(replies=replies or [])
    channel = FakeChannel()
    service = TelegramConversationService(
        channel, assistant, frozenset({OWNER}), typing_interval=0.01, transcriber=transcriber,
    )
    return service, assistant, channel


async def test_una_nota_de_voz_se_transcribe_se_repite_y_se_contesta():
    transcriber = FakeTranscriber(text="¿Qué decidí sobre el TT?")
    service, assistant, channel = _voice_service(
        transcriber, [AssistantReply(conversation_id="c-1", text="Usar YOLOv8s.")],
    )

    await service.handle(_voice())

    assert transcriber.calls == [(b"OggS-voz-1", "audio/ogg")]
    assert assistant.calls == [("(Nota de voz) ¿Qué decidí sobre el TT?", None)]
    assert assistant.participants == ["Diego"]
    plain = [p for _, p, _ in channel.sent]
    assert plain[0] == "🎤 Escuché: «¿Qué decidí sobre el TT?»"
    assert plain[1] == "Usar YOLOv8s."


async def test_audio_sin_habla_no_llega_al_asistente():
    service, assistant, channel = _voice_service(FakeTranscriber(text="  "))
    await service.handle(_voice())
    assert assistant.calls == []
    assert [p for _, p, _ in channel.sent] == [AUDIO_EMPTY]


async def test_si_falla_la_transcripcion_se_avisa():
    service, assistant, channel = _voice_service(FakeTranscriber(fail=True))
    await service.handle(_voice())
    assert assistant.calls == []
    assert [p for _, p, _ in channel.sent] == [AUDIO_FAILED]


async def test_audio_demasiado_largo_no_se_descarga():
    transcriber = FakeTranscriber(text="hola")
    service, _, channel = _voice_service(transcriber)
    await service.handle(_voice(duration=11 * 60))
    assert transcriber.calls == []
    assert [p for _, p, _ in channel.sent] == [AUDIO_TOO_LONG.format(minutes=10)]


async def test_sin_transcriptor_se_pide_escribir():
    service, _, channel = _voice_service(None)
    await service.handle(_voice())
    assert [p for _, p, _ in channel.sent] == [NO_AUDIO]
