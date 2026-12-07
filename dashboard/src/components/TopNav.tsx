"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";

import { CloseIcon, MenuIcon } from "@/components/icons";
import { ButtonLink, Container } from "@/components/ui";
import { type AssistantStatus, getAssistantStatus } from "@/lib/assistant-client";
import { useAuth } from "@/lib/auth";

interface NavItem {
  href: string;
  label: string;
}

interface NavSection {
  label: string;
  href: string;
  // Rutas que pertenecen a esta sección (para marcarla activa y mostrar su sub-navegación).
  children?: NavItem[];
}

// Agrupado por lo que la persona viene a hacer, no por cómo está construido el backend.
export const NAV_SECTIONS: NavSection[] = [
  { label: "Inicio", href: "/inicio" },
  { label: "Asistente", href: "/assistant" },
  { label: "Telegram", href: "/telegram" },
  {
    label: "Memoria",
    href: "/search",
    children: [
      { href: "/search", label: "Buscar" },
      { href: "/graph", label: "Grafo" },
      { href: "/timeline", label: "Línea de tiempo" },
      { href: "/capture", label: "Capturar" },
    ],
  },
  {
    label: "Pensamiento",
    href: "/explain",
    children: [
      { href: "/explain", label: "Razonamiento" },
      { href: "/cognitive", label: "Siete preguntas" },
      { href: "/contradictions", label: "Contradicciones" },
    ],
  },
  {
    label: "Agentes",
    href: "/routines",
    children: [
      { href: "/routines", label: "Rutinas" },
      { href: "/approvals", label: "Aprobaciones" },
    ],
  },
  { label: "Diagramas", href: "/diagrams" },
];

function matches(pathname: string, href: string): boolean {
  return pathname === href || pathname.startsWith(`${href}/`);
}

function sectionFor(pathname: string): NavSection | undefined {
  return NAV_SECTIONS.find((s) =>
    s.children ? s.children.some((c) => matches(pathname, c.href)) : matches(pathname, s.href),
  );
}

/** Marca de MindOS: un triángulo de la constelación, con el degradado reservado al logotipo. */
export function BrandLogo({ dark = false }: { dark?: boolean }) {
  return (
    <Link href="/inicio" className={`flex items-center gap-2.5 ${dark ? "text-paper" : "text-obsidian"}`}>
      <svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
        <defs>
          <linearGradient id="mindos-mark" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#8052ff" />
            <stop offset="1" stopColor="#15846e" />
          </linearGradient>
        </defs>
        <path d="M12 2.5 22 20.5H2Z" fill="url(#mindos-mark)" />
        <path d="M12 9.5 16.4 17.5H7.6Z" fill={dark ? "#000" : "#fff"} />
        <circle cx="19.5" cy="5" r="1.6" fill="#ffb829" />
      </svg>
      <span className="text-[19px] font-medium tracking-[-0.5px]">MindOS</span>
    </Link>
  );
}

/** Barra de aviso superior: solo aparece cuando el asistente corre en modo demostración. */
function DemoBar() {
  const [status, setStatus] = useState<AssistantStatus | null>(null);

  useEffect(() => {
    let cancelled = false;
    getAssistantStatus()
      .then((s) => !cancelled && setStatus(s))
      .catch(() => {
        // Sin servicio de agentes no hay nada fiable que anunciar; cada vista muestra su error.
      });
    return () => {
      cancelled = true;
    };
  }, []);

  if (status?.provider !== "demo") return null;
  return (
    <div className="bg-void px-5 py-2 text-center text-caption text-silver">
      Modo demostración: el asistente busca en tu memoria pero no razona hasta que configures{" "}
      <code className="font-mono text-mono text-saffron">ANTHROPIC_API_KEY</code>.
    </div>
  );
}

export function TopNav() {
  const pathname = usePathname();
  const { username, logout } = useAuth();
  const [isOpen, setIsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const current = sectionFor(pathname);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 4);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => {
    if (!isOpen) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setIsOpen(false);
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [isOpen]);

  return (
    <>
      <DemoBar />
      <header
        className="sticky top-0 z-30 bg-paper/90 backdrop-blur-md"
        style={{ boxShadow: scrolled ? "var(--shadow-nav)" : undefined }}
      >
        <Container className="flex h-[68px] items-center justify-between gap-6">
          <BrandLogo />

          <nav aria-label="Principal" className="hidden lg:block">
            <ul className="flex items-center gap-1">
              {NAV_SECTIONS.map((section) => {
                const active = current === section;
                return (
                  <li key={section.label}>
                    <Link
                      href={section.href}
                      aria-current={active ? "page" : undefined}
                      className={`relative block rounded-full px-3.5 py-2 text-[15px] transition-colors ${
                        active ? "text-obsidian" : "text-slate hover:text-obsidian"
                      }`}
                    >
                      {section.label}
                      {active && (
                        <span
                          aria-hidden="true"
                          className="absolute -bottom-1 left-1/2 size-1 -translate-x-1/2 rounded-full bg-iris"
                        />
                      )}
                    </Link>
                  </li>
                );
              })}
            </ul>
          </nav>

          <div className="flex items-center gap-2">
            {/* Envueltos: `hidden` en el propio botón choca con su `inline-flex` y no se ocultaba. */}
            <div className="hidden items-center gap-2 sm:flex">
              {/* Entre 1024 y 1280 px no cabe junto a las seis secciones; sigue en Memoria → Capturar. */}
              <ButtonLink href="/capture" variant="ghost" className="lg:hidden xl:inline-flex">
                Capturar
              </ButtonLink>
              <ButtonLink href="/assistant">Preguntar</ButtonLink>
            </div>
            <details className="relative hidden lg:block">
              <summary className="flex size-10 cursor-pointer list-none items-center justify-center rounded-full bg-wash text-caption font-medium text-obsidian uppercase hover:bg-hairline">
                <span className="sr-only">Cuenta de </span>
                {username?.slice(0, 2)}
              </summary>
              <div className="absolute right-0 mt-2 w-52 rounded-2xl bg-paper p-1.5 shadow-pop">
                <p className="truncate px-3 pt-2 pb-1 text-caption text-muted">{username}</p>
                <button
                  onClick={logout}
                  className="w-full rounded-xl px-3 py-2 text-left text-caption text-slate hover:bg-wash hover:text-obsidian"
                >
                  Cerrar sesión
                </button>
              </div>
            </details>
            <button
              onClick={() => setIsOpen(true)}
              aria-expanded={isOpen}
              aria-controls="mobile-nav"
              className="-mr-2 rounded-full p-2 text-obsidian lg:hidden"
            >
              <MenuIcon />
              <span className="sr-only">Abrir menú</span>
            </button>
          </div>
        </Container>

        {current?.children && (
          <div>
            <Container>
              <ul className="-mx-1 flex gap-1.5 overflow-x-auto pb-3">
                {current.children.map((item) => {
                  const active = matches(pathname, item.href);
                  return (
                    <li key={item.href}>
                      <Link
                        href={item.href}
                        aria-current={active ? "page" : undefined}
                        className={`block rounded-full px-4 py-1.5 text-caption whitespace-nowrap transition-colors ${
                          active ? "bg-obsidian text-paper" : "bg-wash text-slate hover:text-obsidian"
                        }`}
                      >
                        {item.label}
                      </Link>
                    </li>
                  );
                })}
              </ul>
            </Container>
          </div>
        )}
      </header>

      {isOpen && (
        <div className="fixed inset-0 z-40 lg:hidden">
          <button aria-label="Cerrar menú" onClick={() => setIsOpen(false)} className="absolute inset-0 bg-void/50" />
          <nav
            id="mobile-nav"
            aria-label="Principal"
            className="absolute inset-y-0 right-0 flex w-80 max-w-[88vw] flex-col overflow-y-auto bg-paper"
          >
            <div className="flex h-16 items-center justify-between border-b border-hairline px-5">
              <BrandLogo />
              <button onClick={() => setIsOpen(false)} className="-mr-2 rounded-md p-2">
                <CloseIcon />
                <span className="sr-only">Cerrar menú</span>
              </button>
            </div>
            <ul className="flex-1 px-5 py-4">
              {NAV_SECTIONS.map((section) => (
                <li key={section.label} className="border-b border-hairline py-3 last:border-b-0">
                  <Link
                    href={section.href}
                    onClick={() => setIsOpen(false)}
                    className={`serif-title text-[24px] ${current === section ? "text-obsidian" : "text-slate"}`}
                  >
                    {section.label}
                  </Link>
                  {section.children && (
                    <ul className="mt-2 space-y-1">
                      {section.children.map((item) => (
                        <li key={item.href}>
                          <Link
                            href={item.href}
                            onClick={() => setIsOpen(false)}
                            aria-current={matches(pathname, item.href) ? "page" : undefined}
                            className={`block py-1.5 text-body-sm ${
                              matches(pathname, item.href) ? "font-medium text-obsidian" : "text-slate"
                            }`}
                          >
                            {item.label}
                          </Link>
                        </li>
                      ))}
                    </ul>
                  )}
                </li>
              ))}
            </ul>
            <div className="flex items-center justify-between border-t border-hairline px-5 py-4">
              <span className="truncate text-caption text-slate">{username}</span>
              <button onClick={logout} className="text-caption text-slate underline underline-offset-4">
                Cerrar sesión
              </button>
            </div>
          </nav>
        </div>
      )}
    </>
  );
}
