import type { Metadata, Viewport } from "next";
import { Inter, JetBrains_Mono, Newsreader } from "next/font/google";
import "./globals.css";

import { ServiceWorkerRegistration } from "@/components/ServiceWorkerRegistration";
import { AuthProvider } from "@/lib/auth";

// Inter: la interfaz entera, con eje óptico para que el texto pequeño y los títulos del vacío
// salgan bien de la misma familia. Newsreader: la serif editorial de los títulos sobre papel,
// siempre en peso 400 (y en cursiva para la frase que continúa el título).
// JetBrains Mono: solo datos técnicos (cron, zonas horarias, identificadores, tokens).
const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  axes: ["opsz"],
});

const newsreader = Newsreader({
  variable: "--font-newsreader",
  subsets: ["latin"],
  style: ["normal", "italic"],
  axes: ["opsz"],
});

const jetBrainsMono = JetBrains_Mono({
  variable: "--font-jetbrains-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "MindOS",
  description: "Tu memoria de largo plazo, con un agente que la consulta, la conecta y actúa por ti.",
  appleWebApp: { capable: true, statusBarStyle: "default", title: "MindOS" },
};

export const viewport: Viewport = {
  themeColor: "#ffffff",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="es" className={`${inter.variable} ${newsreader.variable} ${jetBrainsMono.variable} h-full antialiased`}>
      <body className="flex h-full min-h-full flex-col">
        <ServiceWorkerRegistration />
        <AuthProvider>{children}</AuthProvider>
      </body>
    </html>
  );
}
