const STORAGE_KEY = "ccna-quiz-progress-v1";

const state = {
  catalog: null,
  chapters: new Map(),
  view: "home",
  currentChapterId: null,
  queue: [],
  index: 0,
  selected: [],
  answered: false,
  sessionResults: [],
  options: { shuffle: false, instant: true },
  progress: loadProgress(),
};

const $ = (id) => document.getElementById(id);

function loadProgress() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
  } catch {
    return {};
  }
}

function saveProgress() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state.progress));
}

function keyFor(chapterId, questionId) {
  return `${chapterId}:${questionId}`;
}

function markResult(chapterId, questionId, correct) {
  const k = keyFor(chapterId, questionId);
  const prev = state.progress[k] || { correct: 0, wrong: 0, mastered: false };
  if (correct) {
    prev.correct += 1;
    if (prev.correct >= 2 && prev.wrong === 0) prev.mastered = true;
    if (prev.correct >= 3) prev.mastered = true;
  } else {
    prev.wrong += 1;
    prev.mastered = false;
  }
  prev.last = correct ? "ok" : "ng";
  state.progress[k] = prev;
  saveProgress();
}

async function loadCatalog() {
  const res = await fetch("data/chapters.json");
  state.catalog = await res.json();
}

async function loadChapter(id) {
  if (state.chapters.has(id)) return state.chapters.get(id);
  const meta = state.catalog.chapters.find((c) => c.id === id);
  if (!meta?.ready) return null;
  const res = await fetch(`data/${meta.file}`);
  const data = await res.json();
  state.chapters.set(id, data);
  return data;
}

function showView(name) {
  state.view = name;
  ["viewHome", "viewChapter", "viewQuiz", "viewResult"].forEach((id) => {
    const el = $(id);
    if (!el) return;
    el.hidden = id !== `view${name[0].toUpperCase()}${name.slice(1)}`;
  });
  // Fix mapping: home->viewHome, chapter->viewChapter, quiz->viewQuiz, result->viewResult
  $("viewHome").hidden = name !== "home";
  $("viewChapter").hidden = name !== "chapter";
  $("viewQuiz").hidden = name !== "quiz";
  $("viewResult").hidden = name !== "result";
  $("progressPill").hidden = name !== "quiz";
}

function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function arraysEqual(a, b) {
  if (a.length !== b.length) return false;
  return a.every((v, i) => v === b[i]);
}

function setsEqual(a, b) {
  if (a.length !== b.length) return false;
  const sa = [...a].sort().join(",");
  const sb = [...b].sort().join(",");
  return sa === sb;
}

function normalizeFill(s) {
  return String(s || "")
    .trim()
    .toLowerCase()
    .replace(/[:：]/g, "")
    .replace(/\s+/g, "")
    .replace(/-/g, "");
}

function isCorrect(q, selected) {
  if (q.type === "fill") {
    if (selected.length !== q.answer.length) return false;
    return q.answer.every((ans, i) => normalizeFill(selected[i]) === normalizeFill(ans));
  }
  if (q.type === "ordered" || q.type === "mapping") {
    return arraysEqual(selected, q.answer);
  }
  // grouped / dual_group / multi-select: order-independent
  return setsEqual(selected, q.answer);
}

function countStats() {
  let questions = 0;
  let mastered = 0;
  let ready = 0;
  for (const c of state.catalog.chapters) {
    if (!c.ready) continue;
    ready += 1;
    const data = state.chapters.get(c.id);
    const n = data?.questions?.length || 0;
    questions += n;
    for (let i = 1; i <= n; i++) {
      if (state.progress[keyFor(c.id, i)]?.mastered) mastered += 1;
    }
  }
  return { ready, questions, mastered };
}

async function renderHome() {
  showView("home");
  // preload ready chapters for counts
  await Promise.all(
    state.catalog.chapters.filter((c) => c.ready).map((c) => loadChapter(c.id))
  );
  const stats = countStats();
  $("statChapters").textContent = String(stats.ready);
  $("statQuestions").textContent = String(stats.questions);
  $("statMastered").textContent = String(stats.mastered);

  const wrongStat = countWrongProgress();
  const modeWrong = $("modeWrong");
  const modeWrongDesc = $("modeWrongDesc");
  if (modeWrong && modeWrongDesc) {
    if (wrongStat.count > 0) {
      modeWrong.disabled = false;
      modeWrongDesc.textContent =
        wrongStat.lastNg > 0
          ? `直近の不正解 ${wrongStat.lastNg}問`
          : `復習候補 ${wrongStat.count}問`;
    } else {
      modeWrong.disabled = true;
      modeWrongDesc.textContent = "不正解はまだありません";
    }
  }

  const grid = $("chapterGrid");
  grid.innerHTML = "";
  for (const c of state.catalog.chapters) {
    const data = c.ready ? state.chapters.get(c.id) : null;
    const total = data?.questions?.length || 0;
    let mastered = 0;
    if (data) {
      for (const q of data.questions) {
        if (state.progress[keyFor(c.id, q.id)]?.mastered) mastered += 1;
      }
    }
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "chapter-item";
    btn.disabled = !c.ready;
    btn.innerHTML = `
      <span class="chapter-num">第${String(c.id).padStart(2, "0")}章</span>
      <span>
        <span class="chapter-name">${c.title}</span>
        <span class="chapter-count">${c.ready ? `${total}問` : "準備中"}</span>
      </span>
      <span class="mastery">${c.ready ? `${mastered}/${total}` : "—"}</span>
    `;
    btn.addEventListener("click", () => openChapter(c.id));
    grid.appendChild(btn);
  }
}

async function openChapter(id) {
  const data = await loadChapter(id);
  if (!data) return;
  state.currentChapterId = id;
  $("chapterEyebrow").textContent = `第${id}章`;
  $("chapterTitle").textContent = data.title;
  $("chapterMeta").textContent = `全 ${data.questions.length} 問 · 書籍の問題・解答に準拠`;
  const topics = $("topicList");
  topics.innerHTML = "";
  (data.topics || []).forEach((t) => {
    const s = document.createElement("span");
    s.textContent = t;
    topics.appendChild(s);
  });
  showView("chapter");
}

function startQuiz(items, label) {
  if (!items.length) {
    alert("出題できる問題がありません。");
    return;
  }
  state.queue = state.options.shuffle ? shuffle(items) : items;
  state.index = 0;
  state.sessionResults = [];
  $("progressPill").textContent = label || "演習中";
  $("progressPill").hidden = false;
  showView("quiz");
  renderQuestion();
}

function currentItem() {
  return state.queue[state.index];
}

function renderQuestion() {
  const item = currentItem();
  const q = item.q;
  state.selected = [];
  state.answered = false;

  $("qChapterBadge").textContent = `第${item.chapterId}章 Q${q.id}`;
  const marks = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮";
  let hint;
  if (q.type === "ordered") {
    hint = "下位から順に選択";
  } else if (q.type === "mapping") {
    const n = (q.mappingLabels && q.mappingLabels.length) || q.selectCount || q.answer.length;
    const end = marks[n - 1] || String(n);
    hint = `①〜${end}の順に選択`;
  } else if (q.type === "fill") {
    hint = "空欄に入力";
  } else if (q.type === "dual_group") {
    hint = "グループごとに選択";
  } else if (q.type === "grouped") {
    hint = "該当するものをすべて選択";
  } else if (q.selectCount > 1) {
    hint = `${q.selectCount}つ選択`;
  } else {
    hint = "1つ選択";
  }
  $("qSelectHint").textContent = hint;
  $("qText").textContent = normalizeInline(q.question);

  const mapList = $("mappingList");
  if (q.type === "mapping" && Array.isArray(q.mappingLabels) && q.mappingLabels.length) {
    mapList.hidden = false;
    mapList.innerHTML = "";
    q.mappingLabels.forEach((label, i) => {
      const li = document.createElement("li");
      li.dataset.num = marks[i] || `${i + 1}.`;
      li.textContent = normalizeInline(String(label).replace(/^[①-⑮\d]+[.\s]*/, ""));
      mapList.appendChild(li);
    });
  } else {
    mapList.hidden = true;
    mapList.innerHTML = "";
  }

  const fig = $("qFigure");
  const img = $("qImage");
  if (q.image) {
    fig.hidden = false;
    img.src = q.image;
    img.alt = `第${item.chapterId}章 Q${q.id} の図`;
    img.onclick = () => window.open(q.image, "_blank");
  } else {
    fig.hidden = true;
    img.removeAttribute("src");
    img.onclick = null;
  }

  const note = $("qNote");
  // 図画像があるときはテキスト要約は出さない（解答ネタバレ防止）
  if (!q.image && q.imageNote) {
    note.hidden = false;
    note.textContent = normalizeInline(q.imageNote);
  } else if ((q.type === "grouped" || q.type === "dual_group") && q.imageNote) {
    note.hidden = false;
    note.textContent = normalizeInline(q.imageNote);
  } else {
    note.hidden = true;
  }

  const fillBox = $("fillFields");
  const choiceBox = $("choices");
  if (q.type === "fill") {
    choiceBox.hidden = true;
    choiceBox.innerHTML = "";
    fillBox.hidden = false;
    fillBox.innerHTML = "";
    const labels = Object.values(q.choices || {});
    labels.forEach((label, i) => {
      const row = document.createElement("div");
      row.className = "fill-row";
      const lab = document.createElement("label");
      lab.htmlFor = `fill-${i}`;
      lab.textContent = `${marks[i] || `${i + 1}.`} ${normalizeInline(label)}`;
      const input = document.createElement("input");
      input.id = `fill-${i}`;
      input.type = "text";
      input.autocomplete = "off";
      input.spellcheck = false;
      input.dataset.fillIndex = String(i);
      input.addEventListener("input", syncFillSubmit);
      row.append(lab, input);
      fillBox.appendChild(row);
    });
    $("orderedHint").hidden = false;
    $("orderedHint").textContent = "各空欄に値を入力してください（大文字小文字・コロン有無は無視して判定）";
    $("btnClear").hidden = false;
    $("btnSubmit").disabled = true;
  } else {
    fillBox.hidden = true;
    fillBox.innerHTML = "";
    choiceBox.hidden = false;

    $("orderedHint").hidden = !(q.type === "ordered" || q.type === "mapping" || q.type === "grouped" || q.type === "dual_group");
    if (q.type === "mapping" && q.mappingLabels) {
      $("orderedHint").textContent =
        "①から順に、各項目に対応する選択肢をタップしてください（選択順が答えになります）";
    } else if (q.type === "ordered") {
      $("orderedHint").textContent = "下位層から順に選択してください（選択順が答えになります）";
    } else if (q.type === "dual_group") {
      $("orderedHint").textContent = "①向け・②向けの特徴を、合計で指定数だけ選択してください（順不同）";
    } else if (q.type === "grouped") {
      $("orderedHint").textContent = "各状態に当てはまる説明をすべて選んでください（順不同）";
    }

    $("resultPanel").hidden = true;
    $("btnSubmit").disabled = true;
    $("btnSubmit").hidden = false;
    $("btnClear").hidden = !(q.selectCount > 1 || q.type === "ordered" || q.type === "mapping" || q.type === "grouped" || q.type === "dual_group");

    const pct = ((state.index) / state.queue.length) * 100;
    $("quizBar").style.width = `${pct}%`;
    $("quizCounter").textContent = `${state.index + 1} / ${state.queue.length}`;

    choiceBox.innerHTML = "";
    const keys = Object.keys(q.choices);
    keys.forEach((k) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "choice";
      btn.dataset.key = k;
      btn.innerHTML = `
        <span class="choice-key">${k}</span>
        <span>${escapeHtml(normalizeInline(q.choices[k]))}</span>
        <span class="choice-order" data-order></span>
      `;
      btn.addEventListener("click", () => toggleChoice(k));
      choiceBox.appendChild(btn);
    });
    return;
  }

  $("resultPanel").hidden = true;
  $("btnSubmit").hidden = false;

  const pct = ((state.index) / state.queue.length) * 100;
  $("quizBar").style.width = `${pct}%`;
  $("quizCounter").textContent = `${state.index + 1} / ${state.queue.length}`;
}

function syncFillSubmit() {
  const q = currentItem()?.q;
  if (!q || q.type !== "fill" || state.answered) return;
  const inputs = [...document.querySelectorAll("#fillFields input")];
  const filled = inputs.every((el) => el.value.trim().length > 0);
  $("btnSubmit").disabled = !filled;
}

function escapeHtml(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

/** 表示用: 不自然な改行・連続空白を抑える */
function normalizeInline(s) {
  return String(s || "")
    .replace(/\r\n?/g, "\n")
    .replace(/[ \t\u3000]+/g, " ")
    .replace(/\n+/g, " ")
    .trim();
}

function normalizeBlock(s) {
  return String(s || "")
    .replace(/\r\n?/g, "\n")
    .replace(/[ \t\u3000]+\n/g, "\n")
    .replace(/\n[ \t\u3000]+/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function toggleChoice(key) {
  if (state.answered) return;
  const q = currentItem().q;
  const multi = q.selectCount > 1 || q.type === "ordered" || q.type === "mapping";
  const ordered = q.type === "ordered" || q.type === "mapping";

  if (!multi) {
    state.selected = [key];
  } else if (ordered) {
    const idx = state.selected.indexOf(key);
    if (idx >= 0) {
      state.selected.splice(idx, 1);
    } else if (state.selected.length < q.selectCount) {
      state.selected.push(key);
    }
  } else {
    const idx = state.selected.indexOf(key);
    if (idx >= 0) state.selected.splice(idx, 1);
    else if (state.selected.length < q.selectCount) state.selected.push(key);
  }

  updateChoiceUI();
  const need = q.selectCount || 1;
  $("btnSubmit").disabled = state.selected.length !== need;
}

function updateChoiceUI() {
  const q = currentItem().q;
  const ordered = q.type === "ordered" || q.type === "mapping";
  document.querySelectorAll(".choice").forEach((el) => {
    const k = el.dataset.key;
    const selected = state.selected.includes(k);
    el.classList.toggle("selected", selected);
    const orderEl = el.querySelector("[data-order]");
    if (ordered && selected) {
      orderEl.textContent = String(state.selected.indexOf(k) + 1);
    } else {
      orderEl.textContent = "";
    }
  });
}

function submitAnswer() {
  if (state.answered) return;
  const item = currentItem();
  const q = item.q;

  if (q.type === "fill") {
    state.selected = [...document.querySelectorAll("#fillFields input")].map((el) => el.value.trim());
  }

  const correct = isCorrect(q, state.selected);
  state.answered = true;
  markResult(item.chapterId, q.id, correct);
  state.sessionResults.push({
    chapterId: item.chapterId,
    q,
    selected: [...state.selected],
    correct,
  });

  if (q.type === "fill") {
    document.querySelectorAll("#fillFields input").forEach((el, i) => {
      el.disabled = true;
      const ok = normalizeFill(el.value) === normalizeFill(q.answer[i] || "");
      el.style.borderColor = ok ? "var(--ok, #1a7f37)" : "var(--ng, #c62828)";
    });
  } else {
    document.querySelectorAll(".choice").forEach((el) => {
      el.disabled = true;
      const k = el.dataset.key;
      const isAns = q.answer.includes(k);
      const isSel = state.selected.includes(k);
      if (isAns) el.classList.add(isSel || !(q.type === "ordered" || q.type === "mapping") ? "correct" : "missed");
      if (isSel && !isAns) el.classList.add("wrong");
    });
  }

  // For ordered/mapping, show correct sequence on banner
  const banner = $("resultBanner");
  banner.className = `result-banner ${correct ? "ok" : "ng"}`;
  const ansText = q.answer.join(", ");
  const selText = state.selected.join(", ") || "（未選択）";
  banner.textContent = correct
    ? `正解！ 解答: ${ansText}`
    : `不正解… あなたの解答: ${selText} ／ 正解: ${ansText}`;

  $("explanation").textContent = normalizeBlock(q.explanation) || "（解説を準備中）";

  const explFig = $("explFigure");
  const explImg = $("explImage");
  // 解答・解説用の図（explanationImage）。なければ問題図を再掲して文脈を保つ
  const explSrc = q.explanationImage || (q.image && /図|出力|表/.test(q.question || "") ? q.image : null);
  if (explSrc) {
    explFig.hidden = false;
    explImg.src = explSrc;
    explImg.alt = `第${item.chapterId}章 Q${q.id} 解説の図`;
    explImg.onclick = () => window.open(explSrc, "_blank");
  } else {
    explFig.hidden = true;
    explImg.removeAttribute("src");
    explImg.onclick = null;
  }

  $("resultPanel").hidden = false;
  $("btnSubmit").hidden = true;
  $("btnClear").hidden = true;

  const nextLabel = state.index + 1 >= state.queue.length ? "結果を見る →" : "次の問題 →";
  $("btnNext").textContent = nextLabel;

  const pct = ((state.index + 1) / state.queue.length) * 100;
  $("quizBar").style.width = `${pct}%`;
}

function nextQuestion() {
  if (state.index + 1 >= state.queue.length) {
    renderResult();
    return;
  }
  state.index += 1;
  renderQuestion();
}

function renderResult() {
  const total = state.sessionResults.length;
  const ok = state.sessionResults.filter((r) => r.correct).length;
  const pct = total ? Math.round((ok / total) * 100) : 0;
  $("resultScore").textContent = `${ok} / ${total}（${pct}%）`;
  $("resultSummary").textContent =
    pct === 100
      ? "完璧です。この調子で次の章へ進みましょう。"
      : pct >= 70
        ? "合格ライン付近です。間違えた問題を重点的に復習しましょう。"
        : "基礎の穴が残っています。解説を読み直して弱点復習から再開しましょう。";

  const miss = $("missList");
  miss.innerHTML = "";
  state.sessionResults
    .filter((r) => !r.correct)
    .forEach((r) => {
      const div = document.createElement("div");
      div.className = "miss-item";
      div.innerHTML = `<strong>第${r.chapterId}章 Q${r.q.id}</strong>　${escapeHtml(r.q.question.slice(0, 80))}${r.q.question.length > 80 ? "…" : ""}<br/>正解: ${r.q.answer.join(", ")}`;
      miss.appendChild(div);
    });

  showView("result");
}

async function collectAllQuestions() {
  const items = [];
  for (const c of state.catalog.chapters) {
    if (!c.ready) continue;
    const data = await loadChapter(c.id);
    for (const q of data.questions) {
      items.push({ chapterId: c.id, q });
    }
  }
  return items;
}

async function collectWrongQuestions() {
  const all = await collectAllQuestions();
  // 直近で不正解の問題を優先。なければ過去に一度でも間違えた未習得を対象にする
  const lastWrong = all.filter((item) => {
    const p = state.progress[keyFor(item.chapterId, item.q.id)];
    return p && p.last === "ng";
  });
  if (lastWrong.length) return lastWrong;
  return all.filter((item) => {
    const p = state.progress[keyFor(item.chapterId, item.q.id)];
    return p && (p.wrong || 0) > 0 && !p.mastered;
  });
}

function countWrongProgress() {
  let lastNg = 0;
  let everWrong = 0;
  for (const [k, p] of Object.entries(state.progress || {})) {
    if (!p) continue;
    if (p.last === "ng") lastNg += 1;
    else if ((p.wrong || 0) > 0 && !p.mastered) everWrong += 1;
  }
  return { count: lastNg || everWrong, lastNg, everWrong };
}

function bindEvents() {
  $("btnHome").addEventListener("click", () => renderHome());
  $("btnBackHome").addEventListener("click", () => renderHome());
  $("btnResultHome").addEventListener("click", () => renderHome());

  $("optShuffle").addEventListener("change", (e) => {
    state.options.shuffle = e.target.checked;
  });
  $("optInstant").addEventListener("change", (e) => {
    state.options.instant = e.target.checked;
  });

  $("btnStartChapter").addEventListener("click", async () => {
    const data = await loadChapter(state.currentChapterId);
    const items = data.questions.map((q) => ({ chapterId: data.chapter, q }));
    startQuiz(items, `第${data.chapter}章`);
  });

  $("btnStartUnmastered").addEventListener("click", async () => {
    const data = await loadChapter(state.currentChapterId);
    const items = data.questions
      .filter((q) => !state.progress[keyFor(data.chapter, q.id)]?.mastered)
      .map((q) => ({ chapterId: data.chapter, q }));
    startQuiz(items, `第${data.chapter}章・未習得`);
  });

  $("btnSubmit").addEventListener("click", submitAnswer);
  $("btnNext").addEventListener("click", nextQuestion);
  $("btnClear").addEventListener("click", () => {
    if (state.answered) return;
    const q = currentItem()?.q;
    if (q?.type === "fill") {
      document.querySelectorAll("#fillFields input").forEach((el) => {
        el.value = "";
      });
      syncFillSubmit();
      return;
    }
    state.selected = [];
    updateChoiceUI();
    $("btnSubmit").disabled = true;
  });

  $("btnQuitQuiz").addEventListener("click", () => {
    if (confirm("演習を中断してホームに戻りますか？")) renderHome();
  });

  $("btnRetryWrong").addEventListener("click", () => {
    const items = state.sessionResults
      .filter((r) => !r.correct)
      .map((r) => ({ chapterId: r.chapterId, q: r.q }));
    startQuiz(items, "弱点復習");
  });

  $("btnRetryAll").addEventListener("click", () => {
    const items = state.sessionResults.map((r) => ({ chapterId: r.chapterId, q: r.q }));
    startQuiz(items, "再チャレンジ");
  });

  document.querySelectorAll(".mode-card").forEach((el) => {
    el.addEventListener("click", async () => {
      const mode = el.dataset.mode;
      if (mode === "chapter") {
        document.getElementById("chapterGrid")?.scrollIntoView({ behavior: "smooth" });
        return;
      }
      if (mode === "wrong") {
        const items = await collectWrongQuestions();
        if (!items.length) {
          alert("復習する間違えた問題がありません。まずは章別練習で解いてみましょう。");
          return;
        }
        startQuiz(shuffle(items), `弱点復習（${items.length}問）`);
        return;
      }
      if (mode === "random") {
        const items = await collectAllQuestions();
        startQuiz(shuffle(items).slice(0, Math.min(30, items.length)), "ランダム30");
      }
    });
  });
}

async function init() {
  bindEvents();
  await loadCatalog();
  await renderHome();
}

init().catch((err) => {
  console.error(err);
  document.body.insertAdjacentHTML(
    "afterbegin",
    `<p style="padding:1rem;color:#b42318">読み込みエラー: ローカルサーバー経由で開いてください（例: python -m http.server）。</p>`
  );
});
