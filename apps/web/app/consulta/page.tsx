"use client";
import {useSearchParams} from "next/navigation";
import {Suspense} from "react";
function Search(){const q=useSearchParams().get("q")||"";return <main className="results"><a className="brand" href="/">§ LexBrasil</a><div className="eyebrow">CONSULTA LEGISLATIVA</div><h1>Pesquisa: {q}</h1><p>A interface de pesquisa está preparada, mas o serviço de consulta ao acervo ainda não foi conectado. Nenhum resultado foi inventado.</p><a href="/">← Nova pesquisa</a></main>}
export default function Page(){return <Suspense fallback={<p>Carregando...</p>}><Search/></Suspense>}
