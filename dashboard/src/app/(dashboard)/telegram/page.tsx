"use client";

import { useEffect, useRef, useState } from "react";

import { AnswerProse } from "@/components/assistant/AnswerProse";
import { Badge, Button, Card, EmptyState, ErrorNotice, PageHeader, Skeleton } from "@/components/ui";
import { ApiError } from "@/lib/api-client";
import {
  type AssistantConversation,
  type AssistantSource,
  type TranscriptMessage,
  listConversations,
} from "@/lib/assistant-client";

const REFRESH_MS = 5000;

type Scope = "telegram" | "todos";

const CHANNEL_LABEL: Record<string, string> = {
  telegram: "Telegram",
  consola: "Consola",
  rutina: "Rutina",
};

function sourcesOf(message: TranscriptMessage): AssistantSource[] {
  const seen = new Map<string, AssistantSource>();
  for (const tool of message.tools) {
    for (const source of tool.sources) {
      const key = source.node_id ?? source.url ?? source.title;
      if (!seen.has(key)) seen.set(key, source);
    }
  }
  return [...seen.values()];
}

function timeAgo(iso: string | null | undefined, now: number): string {
  if (!iso) return "";
  const seconds = Math.max(0, Math.round((now - new Date(iso).getTime()) / 1000));
  if (seconds < 60) return "hace un momento";
  const minutes = Math.round(seconds / 60);
  if (minutes < 60) return `hace ${minutes} min`;
  const hours = Math.round(minutes / 60);
  if (hours < 24) return `hace ${hours} h`;
  return new Date(iso).toLocaleString("es-MX", { dateStyle: "medium", timeStyle: "short" });
}

function ConversationCard({ conversation, now }: { conversation: AssistantConversation; now: number }) {
  const channel = conversation.channel ?? "consola";
  const who = conversation.participant || (channel === "telegram" ? "Alguien en Telegram" : "Tú");
  return (
    <Card as="li">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <Badge tone={channel === "telegram" ? "actividad" : channel === "rutina" ? "agente" : "memoria"}>
            {CHANNEL_LABEL[channel] ?? channel}
          </Badge>
          <p className="text-body-sm font-medium text-obsidian">{who}</p>
        </div>
        <p className="text-caption text-muted">
          {conversation.messages.length} mensajes · {timeAgo(conversation.updated_at, now)}
        </p>
      </div>
      <p className="mt-1 text-caption text-muted">Empezó el {conversation.started_at}</p>

      <ol className="mt-6 space-y-5">
        {conversation.messages.map((message, index) =>
          message.role === "user" ? (
            <li key={index} className="flex flex-col items-end gap-1">
              <p className="mono-label text-muted">{who}</p>
              <p className="w-fit max-w-full rounded-3xl bg-wash px-5 py-3 text-body leading-snug break-words whitespace-pre-wrap text-obsidian sm:max-w-[36rem]">
                {message.text}
              </p>
            </li>
          ) : (
            <li key={index} className="min-w-0">
              <p className="mono-label text-muted">MindOS</p>
              <div className="mt-1 max-w-[44rem]">
                {message.text ? (
                  <AnswerProse text={message.text} sources={sourcesOf(message)} isStreaming={false} />
                ) : (
                  <p className="text-body-sm text-slate italic">(sin texto)</p>
                )}
              </div>
            </li>
          ),
        )}
      </ol>
    </Card>
  );
}

export default function TelegramPage() {
  const [scope, setScope] = useState<Scope>("telegram");
  const [conversations, setConversations] = useState<AssistantConversation[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [now, setNow] = useState(() => Date.now());
  const inFlight = useRef(false);

  useEffect(() => {
    let cancelled = false;
    const tick = () => {
      if (inFlight.current) return;
      inFlight.current = true;
      listConversations({ channel: scope === "telegram" ? "telegram" : undefined, limit: 30 })
        .then((list) => {
          if (cancelled) return;
          setConversations(list);
          setError(null);
        })
        .catch((err: unknown) => {
          if (cancelled) return;
          setError(
            err instanceof ApiError && err.detail
              ? err.detail
              : "No se pudo conectar con MindOS. Revisa que el servidor esté en marcha.",
          );
        })
        .finally(() => {
          inFlight.current = false;
          if (!cancelled) setNow(Date.now());
        });
    };
    tick();
    const timer = setInterval(() => {
      if (document.visibilityState === "visible") tick();
    }, REFRESH_MS);
    return () => {
      cancelled = true;
      inFlight.current = false;
      clearInterval(timer);
    };
  }, [scope]);

  function changeScope(next: Scope) {
    if (next === scope) return;
    setConversations(null);
    setScope(next);
  }

  return (
    <div>
      <PageHeader
        title="Telegram"
        continuation="lo que se habla con el bot"
        description="Cada chat con el bot es una conversación con MindOS. Esta vista se actualiza sola cada 5 segundos."
        actions={
          <>
            <Button type="button" variant={scope === "telegram" ? "primary" : "ghost"} onClick={() => changeScope("telegram")}>
              Solo Telegram
            </Button>
            <Button type="button" variant={scope === "todos" ? "primary" : "ghost"} onClick={() => changeScope("todos")}>
              Todos los canales
            </Button>
          </>
        }
      />

      <p role="status" className="mb-6 flex items-center gap-2.5 text-body-sm text-slate">
        <span aria-hidden="true" className="size-1.5 shrink-0 rounded-full bg-iris" />
        En vivo · última revisión {new Date(now).toLocaleTimeString("es-MX")}
      </p>

      {error && (
        <div className="mb-6">
          <ErrorNotice>{error}</ErrorNotice>
        </div>
      )}

      {conversations === null && !error ? (
        <div className="space-y-4">
          <Skeleton className="h-40" />
          <Skeleton className="h-40" />
        </div>
      ) : conversations && conversations.length === 0 ? (
        <EmptyState title="Todavía no hay conversaciones">
          {scope === "telegram"
            ? "Escríbele al bot de Telegram y el chat aparecerá aquí en unos segundos."
            : "Pregunta algo en el Asistente o escríbele al bot de Telegram."}
        </EmptyState>
      ) : (
        <ul className="space-y-6">
          {conversations?.map((conversation) => (
            <ConversationCard key={conversation.conversation_id} conversation={conversation} now={now} />
          ))}
        </ul>
      )}
    </div>
  );
}
