"use client";

import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState, useSyncExternalStore } from "react";

import { Constellation } from "@/components/Constellation";
import { BrandLogo } from "@/components/TopNav";
import { ArrowLink, Badge, Button, ErrorNotice } from "@/components/ui";
import { ApiError, GATEWAY_URL } from "@/lib/api-client";
import { useAuth } from "@/lib/auth";

const HOME = "/inicio";

function isLoopback(hostname: string): boolean {
  return hostname === "localhost" || hostname === "127.0.0.1" || hostname === "[::1]";
}

/**
 * La consola publicada (p.ej. en Vercel) apunta a un Gateway en localhost, que solo existe en la
 * máquina donde corre MindOS.
 */
function remotePageLocalGatewaySnapshot(): boolean {
  try {
    return isLoopback(new URL(GATEWAY_URL).hostname) && !isLoopback(window.location.hostname);
  } catch {
    return false;
  }
}

// El origen de la página no cambia mientras está abierta: no hay nada a qué suscribirse.
const subscribeNever = () => () => {};

/**
 * Vista previa: la consola publicada abierta en un equipo donde MindOS no está corriendo. Ahí no
 * se intenta entrar: se explica en vez de fallar. Si el Gateway local responde (la consola de
 * Vercel abierta en la misma máquina que el servidor), se entra con normalidad.
 */
function usePreviewMode(): boolean {
  const remote = useSyncExternalStore(subscribeNever, remotePageLocalGatewaySnapshot, () => false);
  const [gatewayUp, setGatewayUp] = useState<boolean | null>(null);

  useEffect(() => {
    if (!remote) return;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 5000);
    fetch(`${GATEWAY_URL}/health`, { signal: controller.signal, cache: "no-store" })
      .then((res) => setGatewayUp(res.ok))
      .catch(() => setGatewayUp(false))
      .finally(() => clearTimeout(timer));
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [remote]);

  return remote && gatewayUp === false;
}

const fieldClass =
  "mt-1.5 min-h-12 w-full rounded-2xl border border-hairline-strong bg-paper px-4 py-3 text-body-sm text-obsidian placeholder:text-muted";

function LoginForm() {
  const { login, isAuthenticated } = useAuth();
  const router = useRouter();
  const searchParams = useSearchParams();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const preview = usePreviewMode();
  const [previewNotice, setPreviewNotice] = useState(false);

  // Navegar es un efecto, no parte del render: cubre tanto llegar aquí con sesión abierta como
  // el momento en que `login()` la crea.
  useEffect(() => {
    if (isAuthenticated) router.replace(searchParams.get("from") || HOME);
  }, [isAuthenticated, router, searchParams]);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    if (preview) {
      setPreviewNotice(true);
      return;
    }
    setIsSubmitting(true);
    try {
      await login(username, password);
    } catch (err) {
      setError(
        err instanceof ApiError
          ? err.detail
          : "No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.",
      );
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="flex min-h-dvh flex-1 flex-col lg:flex-row">
      <section className="relative h-[220px] shrink-0 overflow-hidden bg-void text-paper lg:h-auto lg:min-h-dvh lg:w-1/2 lg:min-w-0 lg:shrink">
        <Constellation className="pointer-events-none absolute inset-0 h-full w-full" />
        <div className="relative z-10 flex h-full flex-col justify-between px-6 pt-[max(1.5rem,env(safe-area-inset-top))] pb-6 lg:px-14 lg:pt-16 lg:pb-16">
          <BrandLogo dark />
          <h1 className="void-display max-w-[16rem] text-balance text-[32px] text-paper lg:max-w-[11ch] lg:text-[64px] xl:text-[80px]">
            Tu memoria te estaba esperando
          </h1>
        </div>
      </section>

      <section className="flex min-w-0 flex-1 flex-col justify-center bg-paper px-5 pt-10 pb-[max(2.5rem,env(safe-area-inset-bottom))] lg:w-1/2 lg:px-16 lg:py-20">
        <div className="mx-auto w-full max-w-[24rem]">
          <div className="flex flex-wrap items-center gap-3">
            <h2 id="login-title" className="serif-title text-[32px] leading-tight tracking-[-0.45px] text-obsidian">
              Entrar
            </h2>
            {preview && <Badge tone="memoria">Vista previa</Badge>}
          </div>
          <p className="mt-3 text-body text-slate">
            Entra para conversar con lo que has guardado en MindOS.
          </p>

          <form method="post" onSubmit={handleSubmit} aria-labelledby="login-title" className="mt-8">
            <div>
              <label className="block text-caption font-medium text-obsidian" htmlFor="username">
                Usuario
              </label>
              <input
                id="username"
                name="username"
                type="text"
                autoComplete="username"
                autoCapitalize="none"
                autoCorrect="off"
                spellCheck={false}
                enterKeyHint="next"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                autoFocus
                aria-describedby={error ? "login-error" : undefined}
                className={fieldClass}
              />
            </div>

            <div className="mt-5">
              <label className="block text-caption font-medium text-obsidian" htmlFor="password">
                Contraseña
              </label>
              <input
                id="password"
                name="password"
                type="password"
                autoComplete="current-password"
                enterKeyHint="done"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                aria-describedby={error ? "login-error" : undefined}
                className={fieldClass}
              />
            </div>

            {error && (
              <div id="login-error" className="mt-5">
                <ErrorNotice>{error}</ErrorNotice>
              </div>
            )}

            {previewNotice && (
              <div role="status" className="mt-5 rounded-2xl bg-wash px-5 py-4">
                <p className="text-body-sm font-medium text-obsidian">Esta es una vista previa de la consola.</p>
                <p className="mt-1 text-caption text-slate">
                  El acceso se abre cuando MindOS esté en su servidor. Mientras tanto puedes ver cómo va a quedar.
                </p>
                <ArrowLink href="/produccion" className="mt-3">
                  Ver el camino a producción
                </ArrowLink>
              </div>
            )}

            <Button type="submit" variant="primary" disabled={isSubmitting} className="mt-8 h-12 w-full">
              {isSubmitting ? "Entrando…" : "Entrar"}
            </Button>
          </form>
        </div>
      </section>
    </div>
  );
}

export default function LoginPage() {
  return (
    <Suspense>
      <LoginForm />
    </Suspense>
  );
}
