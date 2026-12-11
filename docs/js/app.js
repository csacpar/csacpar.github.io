/* Autoavaliação CPAR: mural do câmpus. Aplicação de página única, sem dependências.
   Lê data/indice.json e data/anos/<ano>.json (gerados por scripts/consolidar.py). */
(function () {
  'use strict';
  var SIAI = 'https://siai.ufms.br/avaliacao-institucional';
  var main = document.getElementById('conteudo');
  var IDX = null, CACHE = {};

  /* ---------- utilidades ---------- */
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function num(v, d) {
    if (v == null || v === '') return 'sem dado';
    if (typeof v !== 'number') return esc(v);
    var casas = d != null ? d : (Number.isInteger(v) ? 0 : (String(v).split('.')[1] || '').length);
    return v.toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas });
  }
  function pct(v, d) { return v == null ? 'sem dado' : num(v, d) + '%'; }
  function getJSON(u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }); }
  function ano(a) { if (CACHE[a]) return Promise.resolve(CACHE[a]); return getJSON('data/anos/' + a + '.json').then(function (d) { CACHE[a] = d; return d; }); }
  function todosAnos() { return Promise.all(IDX.anos.map(function (x) { return ano(x.ano); })); }
  function nomeTema(t) {
    if (!t) return 'Outros';
    if (t.indexOf('outro:') === 0) { var s = t.slice(6).replace(/_/g, ' '); return s.charAt(0).toUpperCase() + s.slice(1); }
    return (IDX.nomes_temas || {})[t] || t;
  }
  function nomeCurso(c) { return c ? ((IDX.nomes_cursos || {})[c] || (IDX.cursos[c] || {}).nome || c) : 'Câmpus'; }
  var ICONE = {
    salas_aula: '🏫', laboratorios: '🔬', biblioteca: '📚', internet_wifi: '📶', equipamentos_ti: '💻', alimentacao: '🍽️',
    transporte: '🚌', espacos_esportivos: '🏀', convivencia_lazer: '🛋️', acessibilidade_inclusao: '♿', seguranca: '🛡️',
    limpeza_conservacao: '🧹', banheiros: '🚻', estacionamento: '🅿️', infraestrutura_geral: '🏗️', comunicacao: '📣',
    atendimento_administrativo: '🗂️', assistencia_estudantil: '💸', saude_apoio_psicologico: '💚', ensino_docentes: '👩‍🏫',
    curriculo_ppc: '🧭', coordenacao_curso: '🧑‍💼', gestao_direcao: '🏛️', pesquisa: '🔎', extensao: '🤝', estagio: '💼',
    pos_graduacao: '🎓', internacionalizacao: '🌎', egressos: '🎉', eventos_cultura: '🎭', capacitacao_servidores: '📈',
    condicoes_trabalho: '🧰', autoavaliacao_participacao: '🗳️', imagem_instituicao: '⭐', evasao_permanencia: '🚪', sustentabilidade: '🌱',
    desempenho_estudantes: '📝', desempenho_servidores: '🏅', participacao_estudantil: '✊', orcamento: '💰',
    documentos_sistemas: '📄', planejamento: '🗺️', oferta_cursos: '📘', administracao_central: '🏢',
    responsabilidade_social: '🫶', programas_academicos: '🧪', empreendedorismo: '🚀'
  };
  function ico(t) { return ICONE[t] || '💬'; }
  function tagTema(t) { return '<a class="tag" href="#/tema/' + encodeURIComponent(t || 'outro:outros') + '">' + ico(t) + ' ' + esc(nomeTema(t)) + '</a>'; }
  function tagCurso(c) { return c ? '<a class="tag" href="#/curso/' + encodeURIComponent(c) + '">🎓 ' + esc(nomeCurso(c)) + '</a>' : ''; }
  var DOC = '<svg aria-hidden="true"><use href="#i-doc"/></svg>';
  function linkPag(a, p, rot) {
    if (p == null) return '';
    var info = IDX.anos.find(function (x) { return x.ano == a; }) || {};
    var url = (info.fonte || {}).url || '#/sobre';
    var direto = /\.pdf($|\?)/i.test(url);
    return '<a class="fonte" target="_blank" rel="noopener" href="' + esc(direto ? url + '#page=' + p : url) + '" title="Abrir o relatório ' + a + (direto ? ' na página ' + p : ' e ir até a página ' + p) + '">' + DOC + (rot || ('Relatório ' + a + ', p. ' + p)) + '</a>';
  }
  var CLASSE = { fragilidade: 'ruim', oportunidade: 'med', oportunidade_de_melhoria: 'med', potencialidade: 'bom', bem_avaliado: 'bom' };
  var ROT_CLASSE = { ruim: 'Precisa melhorar', med: 'Dá para melhorar', bom: 'Vai bem', neu: 'Sem classificação' };
  function classe(c) { return CLASSE[c] || 'neu'; }
  var ST = { concluida: ['✓', 'Feita'], em_andamento: ['…', 'Andando'], nao_iniciada: ['!', 'Não começou'], proposta: ['+', 'No plano'], cancelada: ['×', 'Cancelada'], sem_informacao: ['?', 'Sem notícia'] };
  var ST_SELO = { concluida: 'bom', em_andamento: 'med', nao_iniciada: 'ruim', cancelada: 'ruim', proposta: 'neu', sem_informacao: 'neu' };
  var PUB = { estudantes: 'Estudantes', docentes: 'Professores', tecnicos: 'Técnicos', coordenadores: 'Coordenações', direcao: 'Direção', egressos: 'Egressos', comunidade_externa: 'Comunidade externa', todos: 'Todos' };
  function nomePub(p) { return PUB[p] || p || 'Todos'; }
  function ultimo() { return IDX.anos[IDX.anos.length - 1]; }
  function curto(a) { return '’' + String(a).slice(2); }
  function plural(n, s, p) { return n + ' ' + (n === 1 ? s : p); }

  /* rótulos legíveis para os números dos cursos (o dado guarda um identificador sem acento) */
  var NUM_FIXO = {
    CC: 'CC', CPC: 'CPC', ENADE: 'ENADE', IDD: 'IDD', guia_da_faculdade: 'Guia da Faculdade',
    guia_do_estudante_estrelas: 'Guia do Estudante (estrelas)', guia_estudante_estrelas: 'Guia do Estudante (estrelas)',
    reprovacao_maior_pct: 'Maior reprovação (%)', carga_horaria_nova: 'Nova carga horária', egressos_total_historico: 'Egressos, total histórico',
    atividades_complementares_horas_aula: 'Atividades complementares (horas-aula)', membros_colegiado: 'Membros do colegiado',
    docentes_colegiado: 'Professores no colegiado', estudantes_colegiado: 'Estudantes no colegiado', docentes_nde: 'Professores no NDE',
    bolsistas_pibid: 'Bolsistas PIBID', bolsistas_pet_saude: 'Bolsistas PET-Saúde', vagas_por_ano: 'Vagas por ano',
    evasao_ingressantes_2012: 'Evasão dos ingressantes de 2012', egressos_total: 'Total de egressos',
    reprovacao_administracao_sistemas_informacao_2012_1: 'Reprovação em Administração de Sistemas de Informação 2012/1',
    reprovacao_calculo_I_2012_1: 'Reprovação em Cálculo I 2012/1', reprovacao_fundamentos_analise_real_I_2011_2: 'Reprovação em Fundamentos de Análise Real I 2011/2',
    reprovacao_gestao_estrategica_2012_1: 'Reprovação em Gestão Estratégica 2012/1', reprovacao_metodos_tecnicas_pesquisa_2012_1: 'Reprovação em Métodos e Técnicas de Pesquisa 2012/1',
    reprovacao_pct_geometria_euclidiana_desenho_geometrico_i_2016_1: 'Reprovação (%) em Geometria Euclidiana e Desenho Geométrico I 2016/1',
    reprovacao_teoria_dos_jogos_2012_1: 'Reprovação em Teoria dos Jogos 2012/1', estudantes_aptos_avaliacao: 'Estudantes aptos a avaliar'
  };
  var NUM_PAL = {
    auxilio: 'auxílio', alimentacao: 'alimentação', permanencia: 'permanência', psicologicos: 'psicológicos', horaria: 'horária',
    docentes: 'professores', avaliacao: 'avaliação', evasao: 'evasão', tecnicos: 'técnicos', diplomacao: 'diplomação', pct: '(%)', sic: '(sic)',
    reprovacao: 'reprovação', aptos: 'aptos a avaliar', respondentes: 'que responderam', calculo: 'Cálculo', analise: 'Análise', administracao: 'Administração',
    informacao: 'Informação', gestao: 'Gestão', estrategica: 'Estratégica', metodos: 'Métodos', tecnicas: 'Técnicas', geometrico: 'Geométrico', i: 'I'
  };
  function rotNum(k) {
    k = String(k || '');
    if (NUM_FIXO[k]) return NUM_FIXO[k];
    var t = k.split('_'), out = [], disc = /^reprovacao_/.test(k);
    for (var i = 0; i < t.length; i++) {
      var w = t[i];
      if (/^\d{4}$/.test(w) && /^[12]$/.test(t[i + 1] || '')) { out.push(w + '/' + t[i + 1]); i++; continue; }
      if (disc && i > 0 && w === 'pct') { out[0] = out[0] + ' (%)'; continue; }
      w = NUM_PAL[w] || w;
      if (disc && i > 0 && !/^\d/.test(w) && !/^(dos|das|de|da|do|e)$/.test(w)) w = w.charAt(0).toUpperCase() + w.slice(1);
      out.push(w);
    }
    if (t[0] === 'estudantes' && t[1] === 'aptos') out.splice(0, 2, 'estudantes aptos a avaliar');
    if (disc) out.splice(1, 0, 'em');
    var r = out.join(' ').replace(/\s+/g, ' ').replace('estudantes aptos a avaliar a avaliar', 'estudantes aptos a avaliar').replace(' avaliação ', ' ');
    return r.charAt(0).toUpperCase() + r.slice(1);
  }
  var dica = document.createElement('div'); dica.className = 'dica'; dica.setAttribute('role', 'tooltip'); document.body.appendChild(dica);
  document.addEventListener('mousemove', function (e) {
    var t = e.target.closest && e.target.closest('[data-dica]');
    if (!t) { dica.style.display = 'none'; return; }
    dica.innerHTML = t.getAttribute('data-dica'); dica.style.display = 'block';
    var x = Math.min(e.clientX + 14, innerWidth - dica.offsetWidth - 8), y = e.clientY + 16;
    if (y + dica.offsetHeight > innerHeight) y = e.clientY - dica.offsetHeight - 10;
    dica.style.left = x + 'px'; dica.style.top = y + 'px';
  });

  /* ---------- componentes ---------- */
  // post: o bloco básico do mural
  function post(o) {
    var cab = o.semCab ? '' : '<header class="post-cab"><span class="av" aria-hidden="true"></span><div class="post-quem"><b>CSA CPAR</b><span>' + esc(o.quando || '') + '</span></div>' + (o.selo ? '<span class="selo ' + o.selo[0] + '">' + esc(o.selo[1]) + '</span>' : '') + '</header>';
    var pe = (o.fonte || o.mais) ? '<footer class="post-pe">' + (o.fonte || '<span></span>') + (o.mais ? '<a class="ver" href="' + o.mais[0] + '">' + esc(o.mais[1]) + '</a>' : '') + '</footer>' : '';
    return '<article class="post ' + (o.cls || '') + '">' + cab + '<div class="post-corpo">' + o.corpo + '</div>' + pe + '</article>';
  }
  function stories(atual) {
    var s = '<nav class="stories" aria-label="Escolha o ano">';
    s += '<a class="story siai" href="' + SIAI + '" target="_blank" rel="noopener"><span class="story-anel"><span class="story-in">+</span></span><span class="story-rot">Sua vez</span></a>';
    IDX.anos.slice().reverse().forEach(function (x, i) {
      s += '<a class="story' + (x.ano == atual ? ' atual' : '') + '" href="#/ano/' + x.ano + '"' + (x.ano == atual ? ' aria-current="page"' : '') + '><span class="story-anel' + (i > 0 && x.ano != atual ? ' visto' : '') + '"><span class="story-in">' + curto(x.ano) + '</span></span><span class="story-rot">' + x.ano + '</span></a>';
    });
    return s + '</nav>';
  }
  function carrossel(frases) {
    if (!frases || !frases.length) return '';
    var n = frases.length;
    return '<div class="carrossel" tabindex="0" aria-label="Resumo em ' + n + ' partes. Use as setas para passar.">' + frases.map(function (f, i) {
      return '<div class="slide"><span class="slide-n">' + (i + 1) + ' de ' + n + '</span><p>' + esc(f) + '</p></div>';
    }).join('') + '</div><div class="car-nav"><button type="button" class="car-seta" data-dir="-1" aria-label="Card anterior" disabled>&#8249;</button><div class="pontos">' +
      frases.map(function (_, i) { return '<button type="button" data-i="' + i + '" aria-label="Ir para o card ' + (i + 1) + '"' + (i ? '' : ' class="on" aria-current="true"') + '></button>'; }).join('') +
      '</div><button type="button" class="car-seta" data-dir="1" aria-label="Próximo card"' + (n > 1 ? '' : ' disabled') + '>&#8250;</button></div>';
  }
  function ligaCarrosseis() {
    main.querySelectorAll('.carrossel').forEach(function (c) {
      var nav = c.nextElementSibling, slides = c.children, atual = 0;
      if (!nav) return;
      var pts = nav.querySelectorAll('.pontos button'), setas = nav.querySelectorAll('.car-seta');
      function marca(i) {
        atual = i;
        pts.forEach(function (p, k) { p.classList.toggle('on', k === i); if (k === i) p.setAttribute('aria-current', 'true'); else p.removeAttribute('aria-current'); });
        setas[0].disabled = i <= 0; setas[1].disabled = i >= slides.length - 1;
      }
      function vai(i) {
        i = Math.max(0, Math.min(slides.length - 1, i));
        var s = slides[i];
        c.scrollTo({ left: s.offsetLeft - (c.clientWidth - s.offsetWidth) / 2, behavior: 'smooth' });
        marca(i);
      }
      c.addEventListener('scroll', function () {
        var meio = c.scrollLeft + c.clientWidth / 2, melhor = 0, dist = Infinity;
        for (var k = 0; k < slides.length; k++) {
          var d = Math.abs(slides[k].offsetLeft + slides[k].offsetWidth / 2 - meio);
          if (d < dist) { dist = d; melhor = k; }
        }
        if (melhor !== atual) marca(melhor);
      }, { passive: true });
      pts.forEach(function (p) { p.addEventListener('click', function () { vai(+p.dataset.i); }); });
      setas.forEach(function (b) { b.addEventListener('click', function () { vai(atual + (+b.dataset.dir)); }); });
      c.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight') { e.preventDefault(); vai(atual + 1); }
        else if (e.key === 'ArrowLeft') { e.preventDefault(); vai(atual - 1); }
      });
    });
  }
  function barra(it, rotExtra) {
    var max = it.escala_max || 5, k = classe(it.classificacao_relatorio), v, w, rot;
    if (it.media != null) { v = it.media; w = Math.max(2, (v / max) * 100); rot = num(v, 2) + '<small>de ' + max + '</small>'; }
    else if (it.pct_positivo != null) { v = it.pct_positivo; w = Math.max(2, v); rot = pct(v) + '<small>positivas</small>'; }
    else return '';
    return '<div class="barra"><div class="rot">' + esc(it.pergunta) + (rotExtra ? ' <span class="muted">(' + esc(rotExtra) + ')</span>' : '') + (k !== 'neu' ? ' <span class="sr">(' + ROT_CLASSE[k] + ')</span>' : '') + '</div>' +
      '<div class="linha-b"><div class="trilho-b" aria-hidden="true"><div class="enche ' + k + '" style="width:' + w.toFixed(1) + '%"></div></div><div class="val">' + rot + '</div></div></div>';
  }
  function legendaBarras() {
    return '<div class="legenda"><span><i style="background:var(--verde)"></i>Vai bem</span><span><i style="background:var(--laranja)"></i>Dá para melhorar</span><span><i style="background:var(--coral)"></i>Precisa melhorar</span><span><i style="background:var(--azul)"></i>Relatório não classificou</span></div>';
  }
  function itemLista(a, it, campo) {
    return '<li>' + tagTema(it.tema) + tagCurso(it.curso) + '<p class="item-txt">' + esc(it[campo || 'texto']) + '</p>' +
      (it.evidencia ? '<p class="item-ev">' + esc(it.evidencia) + '</p>' : '') + linkPag(a, it.pagina) + '</li>';
  }
  function acaoHTML(a, it, acompanhada) {
    var st = it.status || (acompanhada ? 'sem_informacao' : 'proposta'), s = ST[st] || ST.sem_informacao;
    var meta = [it.prazo && ('Prazo: ' + esc(it.prazo)), it.ano_origem && ('Plano de ' + esc(it.ano_origem))].filter(Boolean).join('. ');
    return '<div class="acao"><div class="acao-ico ' + st + '" aria-hidden="true">' + s[0] + '</div><div><span class="selo ' + ST_SELO[st] + '">' + s[1] + '</span> ' + tagTema(it.tema) + tagCurso(it.curso) +
      '<p>' + esc(it.acao) + '</p>' + (it.detalhe ? '<p class="pequeno muted">' + esc(it.detalhe) + '</p>' : '') +
      (meta ? '<p class="pequeno muted">' + meta + '</p>' : '') + linkPag(a, it.pagina) + '</div></div>';
  }
  function progressoAcoes(st) {
    var tot = 0; for (var k in st) tot += st[k]; if (!tot) return '';
    var cores = { concluida: 'var(--verde)', em_andamento: 'var(--laranja)', nao_iniciada: 'var(--coral)', cancelada: 'var(--coral)', sem_informacao: 'var(--tinta-3)' };
    var seg = '', leg = '';
    ['concluida', 'em_andamento', 'nao_iniciada', 'cancelada', 'sem_informacao'].forEach(function (k) {
      if (!st[k]) return;
      seg += '<span style="width:' + (st[k] / tot * 100) + '%;background:' + cores[k] + '"></span>';
      leg += '<span><i style="background:' + cores[k] + '"></i>' + ST[k][1] + ': <b>' + st[k] + '</b></span>';
    });
    return '<div class="placar"><b>' + (st.concluida || 0) + '</b><span class="muted">de ' + tot + ' ações do plano anterior foram feitas</span></div><div class="progresso" role="img" aria-label="Situação das ações acompanhadas">' + seg + '</div><div class="legenda">' + leg + '</div>';
  }
  function graficoLinha(pts, opt) {
    opt = opt || {};
    if (!pts.length) return '<p class="muted">Sem dados para o gráfico.</p>';
    var W = Math.round(Math.min(600, Math.max(300, (main.clientWidth || 600) - 56))), H = opt.h || 240, m = { l: 40, r: 16, t: 30, b: 28 };
    var fs = W < 420 ? 11 : 12;
    var s = pts.slice().sort(function (p, q) { return p.x - q.x; });
    var xs = s.map(function (p) { return p.x; }), x0 = xs[0], x1 = xs[xs.length - 1];
    if (x0 === x1) { x0 -= 1; x1 += 1; }
    // eixo y com passos redondos (só a escala; os valores dos pontos são os impressos)
    var y0 = opt.ymin != null ? opt.ymin : 0, y1, passos;
    if (opt.ymax != null) { y1 = opt.ymax; passos = opt.ticks || 4; }
    else {
      var mx = Math.max.apply(null, s.map(function (p) { return p.y; })) * 1.12, bruto = (mx - y0) / 4, e = Math.pow(10, Math.floor(Math.log10(bruto)));
      var passo = [1, 2, 2.5, 5, 10].map(function (k) { return k * e; }).find(function (k) { return k >= bruto; });
      passos = Math.ceil((mx - y0) / passo); y1 = y0 + passos * passo;
    }
    function X(v) { return m.l + (v - x0) / (x1 - x0) * (W - m.l - m.r); }
    function Y(v) { return H - m.b - (v - y0) / (y1 - y0) * (H - m.t - m.b); }
    var g = '<svg class="grafico" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(opt.aria || 'Gráfico') + '" style="font-size:' + fs + 'px">';
    for (var i = 0; i <= passos; i++) { var v = y0 + (y1 - y0) * i / passos, yy = Y(v); g += '<line class="eixo" x1="' + m.l + '" x2="' + (W - m.r) + '" y1="' + yy + '" y2="' + yy + '" stroke-dasharray="' + (i ? '2 5' : '') + '"/><text x="' + (m.l - 8) + '" y="' + (yy + 4) + '" text-anchor="end">' + num(v, opt.dec != null ? opt.dec : 0) + (opt.suf || '') + '</text>'; }
    var passoX = (x1 - x0) > 8 ? 2 : 1;
    for (var a = Math.ceil(x0); a <= x1; a += passoX) g += '<text x="' + X(a) + '" y="' + (H - 8) + '" text-anchor="middle">' + curto(a) + '</text>';
    var lacuna = false;
    if (opt.linha !== false) {
      for (var k = 1; k < s.length; k++) {
        var buraco = s[k].x - s[k - 1].x > 1; lacuna = lacuna || buraco;
        g += '<path class="linha' + (buraco ? ' falha' : '') + '" d="M' + X(s[k - 1].x).toFixed(1) + ' ' + Y(s[k - 1].y).toFixed(1) + 'L' + X(s[k].x).toFixed(1) + ' ' + Y(s[k].y).toFixed(1) + '"/>';
      }
    }
    // rótulos: acima ou abaixo do ponto, sem bater em outro rótulo, ponto ou borda
    var caixas = s.map(function (p) { return { x0: X(p.x) - 6, x1: X(p.x) + 6, y0: Y(p.y) - 6, y1: Y(p.y) + 6 }; });
    function bate(c) { return c.x0 < 0 || c.x1 > W || c.y0 < 2 || c.y1 > H - m.b + 2 || caixas.some(function (o) { return c.x0 < o.x1 + 2 && c.x1 > o.x0 - 2 && c.y0 < o.y1 && c.y1 > o.y0; }); }
    var rot = '';
    s.forEach(function (p, i) {
      if (!p.label) return;
      var cx = X(p.x), cy = Y(p.y), w = String(p.label).length * fs * 0.6 + 4, h = fs + 2;
      var ant = s[i - 1], prox = s[i + 1];
      var vale = (!ant || ant.y > p.y) && (!prox || prox.y > p.y) && (ant || prox);
      var V = { a: -10, a2: -10 - h - 2, b: 10 + h, b2: 10 + 2 * h + 2, d: h / 2 - 2, e: h / 2 - 2 };
      var ordem = vale ? ['b', 'a', 'b2', 'a2'] : ['a', 'b', 'a2', 'b2'], cands = [];
      [0, -w / 3, w / 3].forEach(function (dx) { ordem.slice(0, 2).forEach(function (l) { cands.push([l, dx]); }); });
      [0, -w / 3, w / 3].forEach(function (dx) { ordem.slice(2).forEach(function (l) { cands.push([l, dx]); }); });
      cands.push(['d', w / 2 + 9], ['e', -w / 2 - 9]);
      for (var j = 0; j < cands.length; j++) {
        var dy = V[cands[j][0]], dx = cands[j][1];
        var mx = Math.min(Math.max(cx + dx, w / 2 + 2), W - w / 2 - 2), base = cy + dy;
        var c = { x0: mx - w / 2, x1: mx + w / 2, y0: base - h + 2, y1: base + 2 };
        if (!bate(c)) { caixas.push(c); rot += '<text class="rotulo" x="' + mx.toFixed(1) + '" y="' + base.toFixed(1) + '" text-anchor="middle">' + esc(p.label) + '</text>'; return; }
      }
    });
    s.forEach(function (p) {
      g += '<circle class="ponto" cx="' + X(p.x) + '" cy="' + Y(p.y) + '" r="' + (p.r || 5) + '"' + (p.cor ? ' style="fill:' + p.cor + '"' : '') + '/>';
    });
    g += rot;
    s.forEach(function (p) { g += '<circle class="alvo" cx="' + X(p.x) + '" cy="' + Y(p.y) + '" r="14" data-dica="' + esc(p.rot) + '"/>'; });
    return g + '</svg>' + (lacuna ? '<p class="muted pequeno" style="margin:4px 0 0">Linha tracejada: anos sem esse dado nos relatórios.</p>' : '');
  }
  // um ponto por ano: a 1ª etapa quando há etapas; sem etapa, o grupo maior (ex.: currículo antigo com 1 aluno fica de fora)
  function umPonto(l) {
    l = l.filter(function (y) { return y.pct != null; });
    if (!l.length) return null;
    var comEtapa = l.filter(function (y) { return y.etapa; }).sort(function (a, b) { return String(a.etapa).localeCompare(String(b.etapa)); });
    if (comEtapa.length) return comEtapa[0];
    return l.slice().sort(function (a, b) { return (b.populacao || 0) - (a.populacao || 0); })[0];
  }
  function estudantesAno(a) { return umPonto((a.adesao_por_publico || []).filter(function (y) { return y.publico === 'estudantes'; })); }
  function recorrentes() {
    return Object.keys(IDX.temas).map(function (t) {
      var anos = IDX.temas[t].anos, f = 0, ult = [];
      for (var a in anos) if (anos[a].f > 0) { f++; ult.push(+a); }
      return { t: t, f: f, anos: ult.sort() };
    }).filter(function (x) { return x.f >= 2; }).sort(function (a, b) { return b.f - a.f || b.anos[b.anos.length - 1] - a.anos[a.anos.length - 1]; });
  }
  function listaAlta(n) {
    return '<ol class="alta">' + recorrentes().slice(0, n).map(function (r) {
      return '<li><a href="#/tema/' + encodeURIComponent(r.t) + '"><span><b>' + ico(r.t) + ' ' + esc(nomeTema(r.t)) + '</b><small>Problema em ' + plural(r.f, 'relatório', 'relatórios') + ', o último em ' + r.anos[r.anos.length - 1] + '</small></span></a></li>';
    }).join('') + '</ol>';
  }
  function chipsCursos(atual, escuro) {
    return Object.keys(IDX.cursos).sort(function (a, b) { return nomeCurso(a).localeCompare(nomeCurso(b)); }).map(function (k) {
      return '<a class="chip' + (k === atual ? ' ativo' : '') + '" href="#/curso/' + encodeURIComponent(k) + '">' + esc(nomeCurso(k)) + '</a>';
    }).join('');
  }
  function perfil(o) {
    return '<section class="perfil">' + (o.antes || '') + '<div class="perfil-topo"><div class="perfil-av' + (o.emoji ? ' emoji' : '') + '" aria-hidden="true">' + o.av + '</div><div class="contadores">' +
      o.cont.map(function (c) { return '<div><b>' + c[0] + '</b><span>' + c[1] + '</span></div>'; }).join('') + '</div></div>' +
      '<h1>' + o.titulo + '</h1>' + (o.bio ? '<p class="bio">' + o.bio + '</p>' : '') + (o.extra || '') +
      (o.abas ? '<div class="abas-perfil" role="tablist">' + o.abas.map(function (a, i) { return '<button type="button" role="tab" data-aba="' + a[0] + '" aria-selected="' + (i === 0) + '">' + a[1] + '</button>'; }).join('') + '</div>' : '<div style="height:16px"></div>') +
      '</section>';
  }
  function ligaAbas(desenhar) {
    var box = main.querySelector('.abas-perfil'); if (!box) return;
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      box.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-selected', x === b); });
      desenhar(b.getAttribute('data-aba'));
    });
    desenhar(box.querySelector('button').getAttribute('data-aba'));
  }
  function trilho() {
    var t = document.getElementById('trilho');
    t.innerHTML =
      post({ semCab: true, corpo: '<h2>Problemas que mais voltam</h2>' + listaAlta(6) + '<a class="ver pequeno" href="#/temas">Ver todos os assuntos</a>' }) +
      post({ semCab: true, corpo: '<h2>Meu curso</h2><div class="chips">' + chipsCursos() + '</div>' }) +
      '<div class="creditos"><p>Feito pela Comissão Setorial de Avaliação do Câmpus de Paranaíba com os <a href="https://cpar.ufms.br/avaliacao-institucional/" target="_blank" rel="noopener">relatórios oficiais</a>. Críticas não identificam pessoas.</p></div>';
  }

  /* ---------- início: o feed ---------- */
  function pagInicio() {
    var u = ultimo();
    return ano(u.ano).then(function (d) {
      var j = d.jovem || {}, st = u.status_acoes || {}, quando = 'Ciclo ' + u.ano;
      var totAc = 0; for (var k in st) totAc += st[k];
      var est = estudantesAno(u);
      var h = stories(null);

      // post fixado
      var nums = '';
      if (est) nums += '<a href="#/participacao"><b>' + pct(est.pct) + '</b><span>dos estudantes responderam</span></a>';
      if (totAc) nums += '<a href="#/ano/' + u.ano + '"><b>' + (st.concluida || 0) + '/' + totAc + '</b><span>ações do plano anterior feitas</span></a>';
      nums += '<a href="#/anos"><b>' + IDX.anos.length + '</b><span>relatórios, de ' + IDX.anos[0].ano + ' a ' + u.ano + '</span></a>';
      h += '<article class="post fixado"><header class="post-cab"><span class="av" aria-hidden="true"></span><div class="post-quem"><b>CSA CPAR</b><span>Fixado, ciclo ' + u.ano + '</span></div></header>' +
        '<div class="fixado-corpo"><div><h1>Você avaliou.<span>Olha o que deu.</span></h1><p class="manchete">' + esc(j.manchete || '') + '</p></div>' +
        '<div><div class="balao">Sua resposta vira plano de ação.</div><img class="capi" src="assets/mascote_capi.webp" alt="Capi, mascote da autoavaliação" width="128" height="213"></div></div>' +
        '<div class="numeros">' + nums + '</div></article>';

      // resumo em carrossel
      if ((j.resumo_jovem || []).length) h += post({ quando: quando, corpo: '<h2>O ciclo ' + u.ano + ' em ' + j.resumo_jovem.length + ' cards</h2>' + carrossel(j.resumo_jovem), fonte: linkPag(u.ano, 1, 'Relatório completo'), mais: ['#/ano/' + u.ano, 'Abrir o ciclo'] });

      // maior e menor nota dos estudantes (câmpus)
      var cand = (d.indicadores || []).filter(function (x) { return x.media != null && !x.curso && (x.escala_max || 5) === 5 && x.publico === 'estudantes'; });
      if (cand.length >= 2) {
        var ord = cand.slice().sort(function (a, b) { return a.media - b.media; }), pior = ord[0], melhor = ord[ord.length - 1];
        function lado(x, tit) { var k = classe(x.classificacao_relatorio); return '<div><span class="pequeno muted">' + tit + '</span><div class="nota-big"><span class="nota-v">' + num(x.media, 2) + '</span><span class="nota-de">de 5</span></div><div class="medidor"><i class="' + k + '" style="width:' + (x.media / 5 * 100) + '%"></i></div><p>' + esc(x.pergunta) + '</p><p>' + linkPag(u.ano, x.pagina, 'p. ' + x.pagina) + '</p></div>'; }
        h += post({ quando: quando + ', estudantes no câmpus', corpo: '<h2>A nota mais alta e a mais baixa</h2><div class="dupla">' + lado(melhor, 'Mais alta') + lado(pior, 'Mais baixa') + '</div>', mais: ['#/ano/' + u.ano + '/notas', 'Ver todas as notas'] });
      }

      // pontos fortes e fracos intercalados
      var bons = (d.potencialidades || []).filter(function (x) { return !x.curso; }), ruins = (d.fragilidades || []).filter(function (x) { return !x.curso; });
      if (bons.length < 2) bons = d.potencialidades || []; if (ruins.length < 2) ruins = d.fragilidades || [];
      for (var i = 0; i < 3; i++) {
        if (ruins[i]) h += post({ cls: 'ruim', quando: quando, selo: ['ruim', 'Precisa melhorar'], corpo: tagTema(ruins[i].tema) + tagCurso(ruins[i].curso) + '<p class="post-texto">' + esc(ruins[i].texto) + '</p>', fonte: linkPag(u.ano, ruins[i].pagina), mais: ['#/tema/' + encodeURIComponent(ruins[i].tema), 'Histórico do assunto'] });
        if (bons[i]) h += post({ cls: 'bom', quando: quando, selo: ['bom', 'Vai bem'], corpo: tagTema(bons[i].tema) + tagCurso(bons[i].curso) + '<p class="post-texto">' + esc(bons[i].texto) + '</p>', fonte: linkPag(u.ano, bons[i].pagina) });
        if (i === 0 && (d.acoes_acompanhadas || []).length) {
          var feitas = d.acoes_acompanhadas.filter(function (x) { return x.status === 'concluida'; }).slice(0, 2);
          h += post({ quando: quando, corpo: '<h2>Você pediu. O câmpus fez?</h2>' + progressoAcoes(st) + (feitas.length ? '<div style="margin-top:10px">' + feitas.map(function (x) { return acaoHTML(u.ano, x, true); }).join('') + '</div>' : ''), mais: ['#/ano/' + u.ano + '/acoes', 'Ver todas as ações'] });
        }
        if (i === 1 && (d.falas_comunidade || []).length) {
          var f = d.falas_comunidade.find(function (x) { return x.tom === 'sugestao'; }) || d.falas_comunidade[0];
          h += post({ quando: quando, corpo: '<h2>Alguém comentou</h2><div class="fala-bolha">' + esc(f.parafrase) + '</div><p class="fala-meta">' + esc(nomePub(f.publico)) + (f.curso ? ', ' + esc(nomeCurso(f.curso)) : '') + '. Resumo anônimo de um comentário aberto.</p>', fonte: linkPag(u.ano, f.pagina), mais: ['#/ano/' + u.ano + '/falas', 'Mais comentários'] });
        }
      }

      // só no celular: o que no desktop fica na coluna da direita
      h += post({ cls: 'so-mob', quando: 'Todos os anos', corpo: '<h2>Problemas que mais voltam</h2>' + listaAlta(5), mais: ['#/temas', 'Ver todos os assuntos'] });
      h += post({ cls: 'so-mob', quando: 'Meu curso', corpo: '<h2>Qual é o seu curso?</h2><div class="chips">' + chipsCursos() + '</div>' });
      h += post({ cls: 'so-mob', semCab: true, corpo: '<h2>Sua vez de avaliar</h2><p class="muted">Cada relatório nasce das respostas no SIAI. É anônimo e leva poucos minutos.</p><a class="btn btn-am btn-larg" href="' + SIAI + '" target="_blank" rel="noopener">Responder no SIAI</a>' });
      main.innerHTML = h;
      ligaCarrosseis();
    });
  }

  /* ---------- ano a ano ---------- */
  function pagAnos() {
    main.innerHTML = stories(null) + IDX.anos.slice().reverse().map(function (x) {
      var j = x.jovem || {}, e = estudantesAno(x);
      return post({ quando: 'Ciclo ' + x.ano, corpo: '<div class="perfil-topo" style="margin:0 0 10px"><div class="perfil-av" style="width:64px;height:64px;font-size:1.5rem" aria-hidden="true">' + curto(x.ano) + '</div><div class="contadores"><div><b>' + (e ? pct(e.pct) : 'sem dado') + '</b><span>estudantes responderam</span></div><div><b>' + x.n.potencialidades + '</b><span>vão bem</span></div><div><b>' + x.n.fragilidades + '</b><span>a melhorar</span></div></div></div><h2>' + esc(j.manchete || ('Relatório ' + x.ano)) + '</h2>', mais: ['#/ano/' + x.ano, 'Abrir ' + x.ano] });
    }).join('');
  }

  function pagAno(a, abaIni) {
    return ano(a).then(function (d) {
      var j = d.jovem || {}, x = IDX.anos.find(function (y) { return y.ano == a; }) || { n: {} }, e = estudantesAno(x);
      var acomp = d.acoes_acompanhadas || [], plan = d.acoes_planejadas || [];
      var ind = (d.indicadores || []).filter(function (y) { return y.media != null || y.pct_positivo != null; });
      var abas = [['resumo', 'Resumo']];
      if (ind.length) abas.push(['notas', 'Notas']);
      if (acomp.length + plan.length) abas.push(['acoes', 'Ações']);
      if ((d.falas_comunidade || []).length) abas.push(['falas', 'Comentários']);
      abas.push(['sobre', 'Participação']);
      if (abaIni) { var ix = abas.findIndex(function (b) { return b[0] === abaIni; }); if (ix > 0) abas.unshift(abas.splice(ix, 1)[0]); }
      var h = perfil({
        antes: '<div class="anos-mini">' + IDX.anos.slice().reverse().map(function (y) { return '<a href="#/ano/' + y.ano + '" class="' + (y.ano == a ? 'ativo' : '') + '">' + y.ano + '</a>'; }).join('') + '</div>',
        av: curto(a), titulo: esc(j.manchete || ('Relatório ' + a)),
        cont: [[e ? pct(e.pct) : 'sem dado', 'estudantes responderam'], [(d.potencialidades || []).length, 'vão bem'], [(d.fragilidades || []).length, 'a melhorar'], [acomp.length + plan.length, 'ações']],
        bio: 'Ciclo de autoavaliação ' + a + '. ' + linkPag(a, 1, 'Relatório original, ' + ((d.fonte || {}).paginas || '') + ' páginas'),
        abas: abas
      }) + '<div id="aba-corpo"></div>';
      main.innerHTML = h;
      // mantém a ordem visual das abas fixa (resumo primeiro), mas abre na pedida
      var box = main.querySelector('.abas-perfil');
      if (abaIni && box) { var ordem = ['resumo', 'notas', 'acoes', 'falas', 'sobre']; Array.from(box.children).sort(function (p, q) { return ordem.indexOf(p.dataset.aba) - ordem.indexOf(q.dataset.aba); }).forEach(function (b) { box.appendChild(b); }); }
      var corpo = document.getElementById('aba-corpo'), q = 'Ciclo ' + a;

      function lista(arr, tipo) {
        if (!arr.length) return '';
        var cab = arr.slice(0, 5), resto = arr.slice(5);
        return '<ul class="lista">' + cab.map(function (y) { return itemLista(a, y); }).join('') + '</ul>' +
          (resto.length ? '<details class="grupo"><summary>Ver mais ' + resto.length + '</summary><ul class="lista">' + resto.map(function (y) { return itemLista(a, y); }).join('') + '</ul></details>' : '');
      }
      var D = {
        resumo: function () {
          return ((j.resumo_jovem || []).length ? post({ quando: q, corpo: '<h2>Em ' + j.resumo_jovem.length + ' cards</h2>' + carrossel(j.resumo_jovem) }) : '') +
            ((d.fragilidades || []).length ? post({ cls: 'ruim', quando: q, selo: ['ruim', 'Precisa melhorar'], corpo: '<h2>' + plural(d.fragilidades.length, 'ponto a melhorar', 'pontos a melhorar') + '</h2>' + lista(d.fragilidades) }) : '') +
            ((d.potencialidades || []).length ? post({ cls: 'bom', quando: q, selo: ['bom', 'Vai bem'], corpo: '<h2>' + plural(d.potencialidades.length, 'ponto forte', 'pontos fortes') + '</h2>' + lista(d.potencialidades) }) : '') +
            ((d.realizacoes || []).length ? post({ quando: q, corpo: '<h2>Saiu do papel</h2><ul class="lista">' + d.realizacoes.map(function (y) { return itemLista(a, y); }).join('') + '</ul>' }) : '') +
            ((d.cursos || []).length ? post({ quando: q, corpo: '<h2>Os cursos neste ciclo</h2><ul class="lista">' + d.cursos.map(function (c) { return '<li><a class="tag" href="#/curso/' + encodeURIComponent(c.curso) + '">🎓 ' + esc(c.nome_exibicao || nomeCurso(c.curso)) + '</a><p class="item-txt">' + esc(c.resumo || '') + '</p></li>'; }).join('') + '</ul>' }) : '') +
            (d.balanco_critico ? post({ quando: q, corpo: '<h2>O balanço do próprio relatório</h2><p>' + esc(d.balanco_critico) + '</p>' }) : '');
        },
        notas: function () {
          var ORD = ['estudantes', 'todos', 'docentes', 'tecnicos', 'coordenadores', 'direcao', 'egressos', 'comunidade_externa'];
          var pubs = Array.from(new Set(ind.map(function (y) { return y.publico || 'todos'; }))).sort(function (p1, p2) { var i1 = ORD.indexOf(p1), i2 = ORD.indexOf(p2); return (i1 < 0 ? 99 : i1) - (i2 < 0 ? 99 : i2); });
          var cursos = Array.from(new Set(ind.map(function (y) { return y.curso || ''; }))).sort();
          return post({ quando: q + ', ' + ind.length + ' resultados', corpo: '<h2>O que a comunidade respondeu</h2><div class="rolar" id="f-pub" style="margin-bottom:8px">' + pubs.map(function (p, i) { return '<button class="chip" type="button" data-v="' + esc(p) + '" aria-pressed="' + (i === 0) + '">' + esc(nomePub(p)) + '</button>'; }).join('') + '</div>' +
            (cursos.length > 1 ? '<div class="rolar" id="f-cur">' + cursos.map(function (c, i) { return '<button class="chip" type="button" data-v="' + esc(c) + '" aria-pressed="' + (i === 0) + '">' + esc(c ? nomeCurso(c) : 'Câmpus') + '</button>'; }).join('') + '</div>' : '') +
            legendaBarras() + '<div id="notas-corpo"></div>' });
        },
        acoes: function () {
          var st = {}; acomp.forEach(function (y) { var k = y.status || 'sem_informacao'; st[k] = (st[k] || 0) + 1; });
          return (acomp.length ? post({ quando: q, corpo: '<h2>Como andaram as ações anteriores</h2>' + progressoAcoes(st) + '<div style="margin-top:8px">' + acomp.map(function (y) { return acaoHTML(a, y, true); }).join('') + '</div>' }) : '') +
            (plan.length ? post({ quando: q, corpo: '<h2>O que ficou planejado</h2>' + plan.map(function (y) { return acaoHTML(a, y, false); }).join('') }) : '');
        },
        falas: function () {
          return d.falas_comunidade.map(function (f) { return post({ quando: q + ', ' + nomePub(f.publico) + (f.curso ? ', ' + nomeCurso(f.curso) : ''), selo: f.tom === 'elogio' ? ['bom', 'Elogio'] : f.tom === 'critica' ? ['ruim', 'Crítica'] : f.tom === 'sugestao' ? ['neu', 'Sugestão'] : null, corpo: '<div class="fala-bolha">' + esc(f.parafrase) + '</div><div style="margin-top:8px">' + tagTema(f.tema) + '</div>', fonte: linkPag(a, f.pagina) }); }).join('') +
            '<p class="muted pequeno" style="padding:0 8px">Resumos anônimos dos comentários abertos. Ninguém é identificado.</p>';
        },
        sobre: function () {
          var ad = d.adesao || {}, tot = ad.total || {}, m = d.metodologia || {}, c = d.comissao || {};
          var pubs = (ad.por_publico || []).filter(function (y) { return !y.curso; });
          return post({ quando: q, corpo: '<h2>Quem respondeu</h2><div class="tabela-wrap"><table><thead><tr><th>Público</th><th>Etapa</th><th class="n">Respostas</th><th class="n">%</th></tr></thead><tbody>' +
              (tot.pct != null ? '<tr><td><b>Total</b></td><td></td><td class="n">' + (tot.respondentes != null ? num(tot.respondentes) + (tot.populacao != null ? ' de ' + num(tot.populacao) : '') : '') + '</td><td class="n"><b>' + pct(tot.pct) + '</b></td></tr>' : '') +
              pubs.map(function (p) { return '<tr><td>' + esc(nomePub(p.publico)) + '</td><td>' + esc(p.etapa || '') + '</td><td class="n">' + (p.respondentes != null ? num(p.respondentes) + (p.populacao != null ? ' de ' + num(p.populacao) : '') : '') + '</td><td class="n">' + pct(p.pct) + '</td></tr>'; }).join('') +
              '</tbody></table></div>' + (ad.observacao ? '<p class="muted pequeno" style="margin-top:10px">' + esc(ad.observacao) + '</p>' : ''), fonte: linkPag(a, tot.pagina || (pubs[0] || {}).pagina) }) +
            post({ quando: q, corpo: '<h2>Como foi feito</h2><p>' + esc(m.instrumento || '') + '</p>' + (m.escala ? '<p><b>Escala:</b> ' + esc(m.escala) + '</p>' : '') + (m.criterio_classificacao ? '<p><b>Classificação:</b> ' + esc(m.criterio_classificacao) + '</p>' : '') +
              ((m.periodo_coleta || []).length ? '<p><b>Coleta:</b> ' + m.periodo_coleta.map(function (p) { return esc(p.etapa || '') + ' ' + esc(p.inicio || '') + (p.fim ? ' a ' + esc(p.fim) : ''); }).join('; ') + '</p>' : '') +
              (c.portaria ? '<p class="pequeno muted">Comissão: ' + esc(c.portaria) + '</p>' : '') +
              '<a class="btn btn-az" target="_blank" rel="noopener" href="' + esc((d.fonte || {}).url) + '">Abrir o relatório original</a>' +
              ((d.avisos || []).length ? '<details class="grupo" style="margin-top:12px"><summary>Problemas encontrados no documento original (' + d.avisos.length + ')</summary><ul class="lista">' + d.avisos.map(function (y) { return '<li>' + esc(y.texto) + ' ' + linkPag(a, y.pagina, 'p. ' + y.pagina) + '</li>'; }).join('') + '</ul></details>' : '') });
        }
      };
      function desenhaNotas() {
        var fp = document.getElementById('f-pub'), fc = document.getElementById('f-cur');
        function sel(b) { if (!b) return null; var x2 = b.querySelector('[aria-pressed="true"]'); return x2 ? x2.getAttribute('data-v') : null; }
        function pinta() {
          var p = sel(fp), cc = sel(fc), grupos = {};
          ind.filter(function (y) { return (y.publico || 'todos') === p && (fc ? (y.curso || '') === cc : true); }).forEach(function (y) { var g = y.dimensao || nomeTema(y.tema); (grupos[g] = grupos[g] || []).push(y); });
          var ks = Object.keys(grupos);
          document.getElementById('notas-corpo').innerHTML = ks.map(function (g, i) {
            var its = grupos[g];
            return '<details class="grupo"' + (i < 2 ? ' open' : '') + '><summary><span>' + esc(g) + ' <span class="muted">(' + its.length + ')</span></span></summary>' + its.map(function (y) { return barra(y); }).join('') +
              '<p class="pequeno" style="margin:6px 0 12px">' + Array.from(new Set(its.map(function (y) { return y.pagina; }))).map(function (pg) { return linkPag(a, pg, 'p. ' + pg); }).join(' ') + '</p></details>';
          }).join('') || '<p class="muted">Nenhum resultado para essa combinação.</p>';
        }
        [fp, fc].forEach(function (b) { if (b) b.addEventListener('click', function (ev) { var bt = ev.target.closest('button'); if (!bt) return; b.querySelectorAll('button').forEach(function (z) { z.setAttribute('aria-pressed', z === bt); }); pinta(); }); });
        pinta();
      }
      ligaAbas(function (aba) {
        corpo.innerHTML = D[aba]();
        if (aba === 'notas') desenhaNotas();
        ligaCarrosseis();
      });
      if (abaIni) { var bt = main.querySelector('.abas-perfil [data-aba="' + abaIni + '"]'); if (bt) bt.click(); }
    });
  }

  /* ---------- assuntos ---------- */
  function pagTemas() {
    var lista = Object.keys(IDX.temas).map(function (t) {
      var an = IDX.temas[t].anos, f = 0, p = 0, aa = 0;
      for (var k in an) { f += an[k].f ? 1 : 0; p += an[k].p ? 1 : 0; aa += an[k].a + an[k].c; }
      return { t: t, f: f, p: p, a: aa };
    }).sort(function (x, y) { return (y.f - x.f) || (y.p - x.p) || nomeTema(x.t).localeCompare(nomeTema(y.t)); });
    main.innerHTML = '<h1 style="padding:6px 6px 0">Assuntos</h1><p class="muted" style="padding:0 6px">Do RU ao Wi-Fi: tudo o que os relatórios disseram sobre cada assunto. O número vermelho é quantos anos ele apareceu como problema.</p>' +
      '<label class="sr" for="busca">Buscar nos relatórios</label><input id="busca" class="busca" type="search" placeholder="Buscar: ônibus, biblioteca, bolsa, wi-fi" autocomplete="off"><div id="res-busca"></div>' +
      '<div class="mosaico" id="mosaico">' + lista.map(function (r) {
        return '<a class="ladrilho' + (r.f >= 5 ? ' quente' : '') + '" href="#/tema/' + encodeURIComponent(r.t) + '" aria-label="' + esc(nomeTema(r.t)) + (r.f ? ', problema em ' + plural(r.f, 'ano', 'anos') : '') + '">' + (r.f ? '<span class="cont" aria-hidden="true">' + r.f + '</span>' : '') + '<span class="emo" aria-hidden="true">' + ico(r.t) + '</span><b>' + esc(nomeTema(r.t)) + '</b></a>';
      }).join('') + '</div>';
    var campo = document.getElementById('busca'), alvo = document.getElementById('res-busca'), mosaico = document.getElementById('mosaico'), timer;
    campo.addEventListener('input', function () {
      clearTimeout(timer); timer = setTimeout(function () {
        var q = campo.value.trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
        if (q.length < 3) { alvo.innerHTML = ''; mosaico.hidden = false; return; }
        mosaico.hidden = true; alvo.innerHTML = '<div class="carregando">Buscando</div>';
        todosAnos().then(function (ds) {
          var achados = [];
          ds.forEach(function (d) {
            [['fragilidades', 'texto', ['ruim', 'Precisa melhorar']], ['potencialidades', 'texto', ['bom', 'Vai bem']], ['acoes_planejadas', 'acao', ['neu', 'Ação']], ['acoes_acompanhadas', 'acao', ['neu', 'Ação']], ['realizacoes', 'texto', ['bom', 'Feito']], ['falas_comunidade', 'parafrase', ['neu', 'Comentário']], ['indicadores', 'pergunta', ['neu', 'Nota']]].forEach(function (c) {
              (d[c[0]] || []).forEach(function (it) {
                var s = String(it[c[1]] || '') + ' ' + String(it.evidencia || '') + ' ' + String(it.detalhe || '');
                if (s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').indexOf(q) >= 0) achados.push({ a: d.ano, c: c, it: it });
              });
            });
          });
          achados.sort(function (x, y) { return y.a - x.a; });
          alvo.innerHTML = '<p class="muted" style="padding:0 6px">' + plural(achados.length, 'resultado', 'resultados') + (achados.length > 40 ? ', mostrando os 40 mais recentes' : '') + '</p>' + achados.slice(0, 40).map(function (r) {
            var it = r.it, extra = it.media != null ? '<p><b>' + num(it.media) + '</b> de ' + (it.escala_max || 5) + ', ' + esc(nomePub(it.publico)) + '</p>' : '';
            return post({ quando: 'Ciclo ' + r.a, selo: r.c[2], corpo: tagTema(it.tema) + tagCurso(it.curso) + '<p class="post-texto">' + esc(it[r.c[1]]) + '</p>' + extra, fonte: linkPag(r.a, it.pagina) });
          }).join('');
        });
      }, 250);
    });
  }

  function pagTema(t) {
    var T = IDX.temas[t];
    if (!T) { main.innerHTML = post({ semCab: true, corpo: '<h2>Assunto não encontrado</h2><a href="#/temas">Ver todos os assuntos</a>' }); return Promise.resolve(); }
    return todosAnos().then(function (ds) {
      var fa = 0, pa = 0, aa = 0; for (var k in T.anos) { fa += T.anos[k].f ? 1 : 0; pa += T.anos[k].p ? 1 : 0; aa += T.anos[k].a + T.anos[k].c; }
      var h = perfil({ av: ico(t), emoji: true, titulo: esc(nomeTema(t)), cont: [[fa, fa === 1 ? 'ano como problema' : 'anos como problema'], [pa, pa === 1 ? 'ano como ponto forte' : 'anos como ponto forte'], [aa, 'ações']], bio: 'Tudo o que os relatórios disseram sobre este assunto, do mais recente ao mais antigo.' });
      var pts = [];
      ds.forEach(function (d) { (d.indicadores || []).forEach(function (it) { if (it.tema === t && it.media != null && (it.escala_max || 5) === 5 && !it.curso) pts.push({ x: d.ano, y: it.media, r: 4.5, cor: it.publico === 'estudantes' ? 'var(--azul)' : 'var(--tinta-3)', rot: d.ano + ', ' + esc(nomePub(it.publico)) + '<br>' + esc(it.pergunta) + '<br><b>' + num(it.media) + '</b> de 5' }); }); });
      if (pts.length >= 3) h += post({ quando: 'Notas de 1 a 5 no câmpus', corpo: '<h2>Cada ponto é uma pergunta</h2><p class="muted pequeno"><span style="color:var(--azul)">●</span> estudantes, <span style="color:var(--tinta-3)">●</span> outros públicos. Os questionários mudaram com os anos; compare com cuidado.</p>' + graficoLinha(pts, { linha: false, ymin: 1, ymax: 5, ticks: 4, dec: 0, aria: 'Notas do assunto por ano' }) });
      var primeiro = true;
      ds.slice().reverse().forEach(function (d) {
        var f = (d.fragilidades || []).filter(function (x) { return x.tema === t; }), p = (d.potencialidades || []).filter(function (x) { return x.tema === t; });
        var ac = (d.acoes_planejadas || []).filter(function (x) { return x.tema === t; }), cp = (d.acoes_acompanhadas || []).filter(function (x) { return x.tema === t; });
        var r = (d.realizacoes || []).filter(function (x) { return x.tema === t; }), v = (d.falas_comunidade || []).filter(function (x) { return x.tema === t; });
        var ind = (d.indicadores || []).filter(function (x) { return x.tema === t && (x.media != null || x.pct_positivo != null); });
        if (!(f.length + p.length + ac.length + cp.length + r.length + v.length + ind.length)) return;
        h += '<details class="ano-bloco"' + (primeiro ? ' open' : '') + '><summary><span class="ano-n">' + d.ano + '</span>' + (f.length ? '<span class="selo ruim">' + plural(f.length, 'problema', 'problemas') + '</span>' : '') + (p.length ? '<span class="selo bom">' + plural(p.length, 'ponto forte', 'pontos fortes') + '</span>' : '') + (ac.length + cp.length ? '<span class="selo neu">' + plural(ac.length + cp.length, 'ação', 'ações') + '</span>' : '') + (ind.length ? '<span class="selo neu">' + plural(ind.length, 'nota', 'notas') + '</span>' : '') + (r.length ? '<span class="selo bom">' + plural(r.length, 'melhoria feita', 'melhorias feitas') + '</span>' : '') + (v.length ? '<span class="selo neu">' + plural(v.length, 'comentário', 'comentários') + '</span>' : '') + '</summary><div>';
        primeiro = false;
        if (f.length) h += '<h3>Precisa melhorar</h3><ul class="lista">' + f.map(function (x) { return itemLista(d.ano, x); }).join('') + '</ul>';
        if (p.length) h += '<h3>Vai bem</h3><ul class="lista">' + p.map(function (x) { return itemLista(d.ano, x); }).join('') + '</ul>';
        if (ind.length) h += '<h3>Notas</h3>' + legendaBarras() + ind.map(function (x) { return barra(x, nomePub(x.publico) + (x.curso ? ', ' + nomeCurso(x.curso) : '')); }).join('');
        if (cp.length + ac.length) h += '<h3>Ações</h3>' + cp.map(function (x) { return acaoHTML(d.ano, x, true); }).join('') + ac.map(function (x) { return acaoHTML(d.ano, x, false); }).join('');
        if (r.length) h += '<h3>Feito no ano</h3><ul class="lista">' + r.map(function (x) { return itemLista(d.ano, x); }).join('') + '</ul>';
        if (v.length) h += '<h3>Comentários</h3>' + v.map(function (x) { return '<div class="fala-bolha" style="margin-bottom:8px">' + esc(x.parafrase) + '</div>'; }).join('');
        h += '</div></details>';
      });
      main.innerHTML = h;
    });
  }

  /* ---------- cursos ---------- */
  function siglaCurso(c) { var n = nomeCurso(c).split(' ').filter(function (w) { return w.length > 2; }); return (n[0] || c).slice(0, 1) + (n[1] ? n[1].slice(0, 1) : (n[0] || c).slice(1, 2)); }
  function pagCursos() {
    var cs = Object.keys(IDX.cursos).sort(function (a, b) { return nomeCurso(a).localeCompare(nomeCurso(b)); });
    main.innerHTML = '<h1 style="padding:6px 6px 0">Meu curso</h1><p class="muted" style="padding:0 6px">O que estudantes e professores disseram sobre cada curso, ano a ano.</p>' +
      cs.map(function (c) { var an = IDX.cursos[c].anos; return post({ semCab: true, corpo: '<a href="#/curso/' + encodeURIComponent(c) + '" style="display:flex;align-items:center;gap:14px;text-decoration:none;color:inherit"><span class="perfil-av" style="width:58px;height:58px;font-size:1.3rem" aria-hidden="true">' + esc(siglaCurso(c)) + '</span><span><b style="font:700 1.2rem var(--f-tit)">' + esc(nomeCurso(c)) + '</b><br><span class="muted pequeno">Em ' + plural(an.length, 'relatório', 'relatórios') + (an.length ? ', de ' + an[0] + ' a ' + an[an.length - 1] : '') + '</span></span></a>' }); }).join('');
  }

  function pagCurso(c) {
    if (!IDX.cursos[c]) { main.innerHTML = post({ semCab: true, corpo: '<h2>Curso não encontrado</h2><a href="#/cursos">Ver cursos</a>' }); return Promise.resolve(); }
    return todosAnos().then(function (ds) {
      var pts = [];
      ds.forEach(function (d) {
        var x = umPonto(((d.adesao || {}).por_curso || []).filter(function (y) { return y.curso === c && (y.publico === 'estudantes' || !y.publico); }));
        if (x) pts.push({ x: d.ano, y: x.pct, label: pct(x.pct), rot: d.ano + (x.etapa ? ' (' + esc(x.etapa) + ')' : '') + ': <b>' + pct(x.pct) + '</b> dos estudantes' + (x.respondentes != null ? '<br>' + num(x.respondentes) + (x.populacao != null ? ' de ' + num(x.populacao) : '') + ' respostas' : '') });
      });
      var tf = 0, tp = 0; ds.forEach(function (d) { tf += (d.fragilidades || []).filter(function (x) { return x.curso === c; }).length; tp += (d.potencialidades || []).filter(function (x) { return x.curso === c; }).length; });
      var h = perfil({ av: esc(siglaCurso(c)), titulo: esc(nomeCurso(c)), cont: [[IDX.cursos[c].anos.length, 'relatórios'], [tp, 'pontos fortes'], [tf, 'a melhorar']], bio: 'O que os relatórios dizem sobre o curso, do mais recente ao mais antigo.', extra: '<div class="rolar">' + chipsCursos(c) + '</div>' });
      if (pts.length >= 2) h += post({ quando: 'Participação', corpo: '<h2>Quantos estudantes do curso responderam</h2>' + graficoLinha(pts, { suf: '%', aria: 'Participação dos estudantes do curso por ano' }) });
      var primeiro = true;
      ds.slice().reverse().forEach(function (d) {
        var bloco = (d.cursos || []).find(function (x) { return x.curso === c; });
        var f = (d.fragilidades || []).filter(function (x) { return x.curso === c; }), p = (d.potencialidades || []).filter(function (x) { return x.curso === c; });
        var ac = (d.acoes_planejadas || []).filter(function (x) { return x.curso === c; }), cp = (d.acoes_acompanhadas || []).filter(function (x) { return x.curso === c; });
        var ind = (d.indicadores || []).filter(function (x) { return x.curso === c && (x.media != null || x.pct_positivo != null); });
        var v = (d.falas_comunidade || []).filter(function (x) { return x.curso === c; });
        var nums = bloco ? (bloco.numeros || []).concat(bloco.indicadores_externos || []) : [];
        if (!(bloco && (bloco.resumo || nums.length)) && !(f.length + p.length + ac.length + cp.length + ind.length + v.length)) return;
        h += '<details class="ano-bloco"' + (primeiro ? ' open' : '') + '><summary><span class="ano-n">' + d.ano + '</span>' + (f.length ? '<span class="selo ruim">' + plural(f.length, 'problema', 'problemas') + '</span>' : '') + (p.length ? '<span class="selo bom">' + plural(p.length, 'ponto forte', 'pontos fortes') + '</span>' : '') + (ind.length ? '<span class="selo neu">' + plural(ind.length, 'nota', 'notas') + '</span>' : '') + (cp.length + ac.length ? '<span class="selo neu">' + plural(cp.length + ac.length, 'ação', 'ações') + '</span>' : '') + (v.length ? '<span class="selo neu">' + plural(v.length, 'comentário', 'comentários') + '</span>' : '') + ((bloco && (bloco.indicadores_externos || []).length) ? '<span class="selo neu">Avaliações externas</span>' : '') + ((bloco && (bloco.numeros || []).length) ? '<span class="selo neu">Números do curso</span>' : '') + '</summary><div>';
        primeiro = false;
        if (bloco && bloco.resumo) h += '<p>' + esc(bloco.resumo) + '</p>';
        if (nums.length) h += '<div class="chips" style="gap:6px">' + nums.map(function (n) { return '<span class="tag" data-dica="' + esc((n.trecho || '') + ' (p. ' + n.pagina + ')') + '">' + esc(rotNum(n.indicador)) + (n.ano_ref ? ' ' + n.ano_ref : '') + ': ' + num(n.valor) + '</span>'; }).join('') + '</div>';
        if (f.length) h += '<h3>Precisa melhorar</h3><ul class="lista">' + f.map(function (x) { return itemLista(d.ano, x); }).join('') + '</ul>';
        if (p.length) h += '<h3>Vai bem</h3><ul class="lista">' + p.map(function (x) { return itemLista(d.ano, x); }).join('') + '</ul>';
        if (ind.length) {
          var porPub = {}; ind.forEach(function (x) { (porPub[x.publico || 'todos'] = porPub[x.publico || 'todos'] || []).push(x); });
          h += '<h3>Notas</h3>' + legendaBarras() + Object.keys(porPub).map(function (pp) { return '<details class="grupo"><summary><span>' + esc(nomePub(pp)) + ' <span class="muted">(' + porPub[pp].length + ')</span></span></summary>' + porPub[pp].map(function (x) { return barra(x); }).join('') + '</details>'; }).join('');
        }
        if (cp.length + ac.length) h += '<h3>Ações</h3>' + cp.map(function (x) { return acaoHTML(d.ano, x, true); }).join('') + ac.map(function (x) { return acaoHTML(d.ano, x, false); }).join('');
        if (v.length) h += '<h3>Comentários</h3>' + v.map(function (x) { return '<div class="fala-bolha" style="margin-bottom:8px">' + esc(x.parafrase) + '</div>'; }).join('');
        if (bloco && bloco.pagina_inicio) h += '<p style="margin-top:10px">' + linkPag(d.ano, bloco.pagina_inicio, 'Seção do curso no relatório ' + d.ano) + '</p>';
        h += '</div></details>';
      });
      main.innerHTML = h;
    });
  }

  /* ---------- participação e sobre ---------- */
  function pagParticipacao() {
    var pts = [];
    IDX.anos.forEach(function (a) {
      var x = estudantesAno(a);
      if (x) pts.push({ x: a.ano, y: x.pct, label: pct(x.pct), rot: a.ano + (x.etapa ? ' (' + esc(x.etapa) + ')' : '') + ': <b>' + pct(x.pct) + '</b> dos estudantes' + (x.respondentes != null ? '<br>' + num(x.respondentes) + (x.populacao != null ? ' de ' + num(x.populacao) : '') : '') });
    });
    var pubs = ['estudantes', 'docentes', 'tecnicos'];
    var tab = '<div class="tabela-wrap"><table><thead><tr><th>Ano</th>' + pubs.map(function (p) { return '<th class="n">' + nomePub(p) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      IDX.anos.slice().reverse().map(function (x) {
        function cel(p) { var l = (x.adesao_por_publico || []).filter(function (y) { return y.publico === p; }); if (!l.length) return '<td class="n muted">sem dado</td>'; return '<td class="n">' + l.map(function (y) { return pct(y.pct) + (y.etapa ? ' <span class="muted">(' + esc(String(y.etapa).slice(-1)) + 'ª)</span>' : ''); }).join('<br>') + '</td>'; }
        return '<tr><td><a href="#/ano/' + x.ano + '/sobre">' + x.ano + '</a></td>' + pubs.map(cel).join('') + '</tr>';
      }).join('') + '</tbody></table></div>';
    var u = estudantesAno(ultimo());
    main.innerHTML = '<h1 style="padding:6px 6px 0">Participação</h1><p class="muted" style="padding:0 6px">Quanto mais gente responde, mais forte o recado.</p>' +
      post({ quando: 'Estudantes, 1ª etapa de cada ciclo', corpo: (u ? '<div class="placar"><b>' + pct(u.pct) + '</b><span class="muted">dos estudantes responderam em ' + ultimo().ano + '</span></div>' : '') + graficoLinha(pts, { suf: '%', aria: 'Participação dos estudantes por ano' }) + '<p class="muted pequeno">As regras de contagem mudaram entre os ciclos. "Sem dado" quando o relatório não imprime o número.</p>' }) +
      post({ quando: 'Por público', corpo: '<h2>Ano a ano</h2>' + tab }) +
      post({ semCab: true, corpo: '<h2>Sua vez</h2><p class="muted">A avaliação abre no SIAI. É anônima e leva poucos minutos.</p><a class="btn btn-am btn-larg" href="' + SIAI + '" target="_blank" rel="noopener">Responder no SIAI</a>' });
  }

  function pagSobre() {
    var tot = { ind: 0, f: 0, p: 0, a: 0 };
    IDX.anos.forEach(function (x) { tot.ind += x.n.indicadores; tot.f += x.n.fragilidades; tot.p += x.n.potencialidades; tot.a += x.n.acoes_planejadas + x.n.acoes_acompanhadas; });
    main.innerHTML = perfil({ av: 'CSA', titulo: 'De onde vem cada número', cont: [[IDX.anos.length, 'relatórios'], [num(tot.ind), 'notas'], [num(tot.f + tot.p), 'pontos fortes e fracos'], [num(tot.a), 'ações']], bio: 'Este site resume os Relatórios de Autoavaliação Setorial do Câmpus de Paranaíba. Nada aqui é opinião: tudo vem dos relatórios oficiais.' }) +
      post({ semCab: true, corpo: '<h2>As regras</h2><ul class="lista">' +
        '<li><b>Todo número tem página.</b> Toque no ícone de documento para abrir o relatório original.</li>' +
        '<li><b>Conferência automática.</b> Um programa procura cada número na página indicada antes de publicar.</li>' +
        '<li><b>Sem contas novas.</b> Só médias e percentuais impressos. Quando falta, aparece "sem dado".</li>' +
        '<li><b>Ninguém é exposto.</b> Críticas não identificam pessoas. Comentários aparecem resumidos e anônimos.</li>' +
        '<li><b>Cores seguem o relatório.</b> Verde, laranja e vermelho só quando o próprio relatório classificou o item.</li>' +
        '<li><b>Os questionários mudaram</b> com os anos; desde 2022 a coleta é pelo SIAI. Compare anos com cuidado.</li></ul>' }) +
      post({ semCab: true, corpo: '<h2>Relatórios originais</h2><div class="tabela-wrap"><table><thead><tr><th>Ano</th><th class="n">Páginas</th><th>Arquivos</th></tr></thead><tbody>' +
        IDX.anos.slice().reverse().map(function (x) { var f = x.fonte || {}; return '<tr><td>' + x.ano + '</td><td class="n">' + (f.paginas || '') + '</td><td><a target="_blank" rel="noopener" href="' + esc(f.url) + '">PDF</a>, <a href="data/anos/' + x.ano + '.json" download>dados</a></td></tr>'; }).join('') +
        '</tbody></table></div><p class="muted pequeno" style="margin-top:10px">Lista oficial em <a href="https://cpar.ufms.br/avaliacao-institucional/" target="_blank" rel="noopener">cpar.ufms.br/avaliacao-institucional</a>. Não há relatório setorial de 2013 publicado.</p>' }) +
      '<p style="padding:0 6px"><a href="#/participacao">Ver a participação ano a ano</a></p>';
  }

  /* ---------- roteador ---------- */
  var ROTAS = [
    [/^\/?$/, 'inicio', pagInicio], [/^\/anos$/, 'anos', pagAnos], [/^\/ano\/(\d{4})(?:\/(\w+))?$/, 'anos', pagAno],
    [/^\/temas$/, 'temas', pagTemas], [/^\/tema\/(.+)$/, 'temas', pagTema], [/^\/cursos$/, 'cursos', pagCursos],
    [/^\/curso\/(.+)$/, 'cursos', pagCurso], [/^\/participacao$/, 'participacao', pagParticipacao], [/^\/sobre$/, 'sobre', pagSobre]
  ];
  function rotear() {
    var h = decodeURIComponent(location.hash.replace(/^#/, '')) || '/';
    for (var i = 0; i < ROTAS.length; i++) {
      var m = h.match(ROTAS[i][0]);
      if (m) {
        document.querySelectorAll('[data-rota]').forEach(function (a) { if (a.getAttribute('data-rota') === ROTAS[i][1]) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
        var r = ROTAS[i][2](m[1], m[2]);
        var fim = function () { window.scrollTo(0, 0); var h1 = main.querySelector('h1'); document.title = (h1 ? h1.textContent + ' | ' : '') + 'Autoavaliação CPAR'; };
        if (r && r.then) { main.innerHTML = '<div class="carregando" role="status">Carregando</div>'; r.then(fim).catch(erro); } else fim();
        return;
      }
    }
    location.hash = '#/';
  }
  function erro(e) { console.error(e); main.innerHTML = document.getElementById('tpl-erro').innerHTML; }

  function temaEscuro() { var t = document.documentElement.dataset.theme; return t ? t === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches; }
  function marcaTema() { var e = temaEscuro(); document.querySelectorAll('.btn-tema').forEach(function (b) { b.setAttribute('aria-checked', e); }); }
  document.querySelectorAll('.btn-tema').forEach(function (b) {
    b.addEventListener('click', function () {
      var novo = temaEscuro() ? 'light' : 'dark'; document.documentElement.dataset.theme = novo;
      try { localStorage.setItem('tema', novo); } catch (e) {}
      marcaTema();
    });
  });
  marcaTema();
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', marcaTema);

  getJSON('data/indice.json').then(function (d) { IDX = d; trilho(); window.addEventListener('hashchange', rotear); rotear(); }).catch(erro);
})();
