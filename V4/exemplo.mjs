const usuarios = [{ id: 1, nome: "Ana" }],
    filmes = [{ id: 2, titulo: "Rota Lunar"}];

function apresentar(registro) {
    const usuario = usuarios.find((u) => u.id === registro.usuarioId),
        filme = filmes.find((f) => f.titulo === registro.titulo);
    if (!usuario || !filme) throw new Error("Regerência inexistente");
    return usuario.nome + " → " + filme.titulo;
}

console.log(apresentar({ usuarioId: 1, titulo: "Rota Lunar" }));