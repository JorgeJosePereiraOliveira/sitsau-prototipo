let funcionalidadesPermitidas = [];
let funcionalidadeAtualIndex = 0;

function showScreen(id) {
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active-screen'));
  document.getElementById(id).classList.add('active-screen');
}

document.getElementById('cadastro-form').addEventListener('submit', function (e) {
  e.preventDefault();
  const nome = document.getElementById('nome').value;
  const cpf = document.getElementById('cpf').value;
  const senha = document.getElementById('senha').value;
  const cargo = document.getElementById('cargo').value;
  const funcionalidades = Array.from(document.querySelectorAll('input[type="checkbox"]:checked')).map(cb => cb.value);

  fetch('http://localhost:5000/registrar', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ nome_completo: nome, cpf, senha, cargo_sus: cargo, funcionalidades })
  })
    .then(res => res.json())
    .then(data => {
      alert(data.mensagem || data.erro);
      if (data.mensagem) showScreen('login-screen');
    });
});
// exemplo simplificado do que está faltando no fim de script.js
document.getElementById('login-form').addEventListener('submit', function(e) {
  e.preventDefault();
  const cpf = document.querySelector('#login-screen #cpf').value; // usar escopo do login
  const senha = document.getElementById('password').value;
  fetch('http://localhost:5000/login', {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({ cpf, senha })
  })
  .then(r => r.json())
  .then(data => {
    if (data.erro) { alert(data.erro); return; }
    // abrir a primeira funcionalidade recebida do servidor
    console.log(data);
    // navegar para tela apropriada...
  })
  .catch(err => console.error(err));
});

function navegarParaProxima() {
  // lógica para avançar entre telas de funcionalidades
}