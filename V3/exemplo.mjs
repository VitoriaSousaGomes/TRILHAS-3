import {
    filmes,
    relatorio,
    buscarFilme,
    filtrarGenero,
}  from "../projeto-guia/02-node/catalogo.mjs";

console.log(buscarFilme(filmes, 2)); // find: o primeiro que satisfaz

console.log(buscarFilme(filmes, 999)); // find sem resultados: undefined

console.log(filmes.some((f) => f.id === 999)); //some: só responde se existe

console.log(filtrarGenero(filmes, "drama")); // filter: todos os que satisfazem

console.log(filmes.map((f) => f.titulo)); // map: trasforma cada item

console.log(relatorio(filmes));

console.log(relatorio([]));