document.addEventListener("DOMContentLoaded", () => {
  // 1. Marca automaticamente como ativa a rota atual no menu
  const currentPath = window.location.pathname;

  document.querySelectorAll(".navbar .nav-link:not(.dropdown-toggle)").forEach(link => {
    const href = link.getAttribute("href");
    if (href === currentPath) {
      link.classList.add("active");
      link.setAttribute("aria-current", "page");
    }
  });

  // 2. Fecha o menu mobile após clicar em um link
  document.querySelectorAll("#menuPrincipal .nav-link, #menuPrincipal .dropdown-item").forEach(link => {
    link.addEventListener("click", () => {
      const collapseElement = document.getElementById("menuPrincipal");
      if (collapseElement && collapseElement.classList.contains("show")) {
        bootstrap.Collapse.getOrCreateInstance(collapseElement).hide();
      }
    });
  });

  // 3. Botões "Inscrever-se" em Campeonatos: selecionam o jogo e rolam até o formulário
  document.querySelectorAll(".btn-selecionar-campeonato").forEach(btn => {
    btn.addEventListener("click", () => {
      const campId = btn.dataset.campeonatoId;
      const selectCamp = document.getElementById("campeonato_id");
      const secaoForm = document.getElementById("form-inscricao");

      if (selectCamp && campId) {
        selectCamp.value = campId;
      }
      if (secaoForm) {
        secaoForm.scrollIntoView({ behavior: "smooth" });
      }
    });
  });

  // 4. Botões dos Passes em Ingressos: selecionam o passe e rolam até o formulário
  document.querySelectorAll(".btn-selecionar-passe").forEach(btn => {
    btn.addEventListener("click", () => {
      const tipo = btn.dataset.passe;
      const selectPasse = document.getElementById("tipo_ingresso");
      const secaoForm = document.getElementById("form-reserva");

      if (selectPasse && tipo) {
        selectPasse.value = tipo;
      }
      if (secaoForm) {
        secaoForm.scrollIntoView({ behavior: "smooth" });
      }
    });
  });
});