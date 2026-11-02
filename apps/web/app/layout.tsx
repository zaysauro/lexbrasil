import type { ReactNode } from "react";
import "./globals.css";
export const metadata = { title: "LexBrasil — Legislação brasileira", description: "Pesquisa jurídica com referências às fontes oficiais." };
export default function RootLayout({children}:{children:ReactNode}) {return <html lang="pt-BR"><body>{children}</body></html>}
