export const filmes = [
    {
        id: 1,
        titulo: "Além da Janela",
        genero: "drama",
        ano: 2020,
        duracaoMinutos: 90,
    },
    {
        id: 2,
        titulo: "Rota Lunar",
        genero: "ficcao",
        ano: 2022,
        duracaoMinutos: 120,
    },
    {
        id: 3,
        titulo: "Último Trem",
        genero: "suspense",
        ano: 2019,
        duracaoMinutos: 150,
    },
    {
        id: 4,
        titulo: "Pequenos Encontros",
        genero: "drama",
        ano: 2024,
        duracaoMinutos: 60,
    },
];

export function buscarFilme(lista, id) {
    return lista.find((f) => f.id === id);
}

export function filtrarGenero(lista, genero) {
    return lista.find((f) => f.genero === genero);
}

export function relatorio(lista) {
    let total = 0,
        acimaDe100 = 0;
    for (const f of lista) {
        total += f.duracaoMinutos;
        if (f.duracaoMinutos > 100) acimaDe100++;
    }
    return {total, media: lista.length ? total / lista.length : 0, acimaDe100};
}