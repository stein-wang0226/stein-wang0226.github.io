(() => {
  const experts = ["ACD", "ABCD", "B"];

  function moe(capacity) {
    const cards = experts.map((tokens, index) => {
      const admitted = [...tokens.slice(0, capacity)].join("、");
      const dropped = [...tokens.slice(capacity)].join("、");
      const free = Math.max(0, capacity - tokens.length);
      const status = dropped ? `；丢弃 ${dropped}` : free ? `；空 ${free} 槽` : "";
      return [`专家 ${index + 1}`, admitted + status, Math.min(tokens.length, capacity) / capacity, Boolean(dropped)];
    });
    const output = experts.slice(0, 2).reduce((sum, tokens, index) => {
      return tokens.slice(0, capacity).includes("D") ? sum + [1.6, 0.8][index] : sum;
    }, 0);
    return [`${capacity} 槽`, cards, `D 的输出为 (${Number(output.toFixed(1))}, 0)。`];
  }

  function kv(prefix) {
    const pageSize = 16;
    const perRequest = Math.ceil(35 / pageSize);
    const shared = Math.floor(prefix / pageSize);
    const privatePages = perRequest - shared;
    const uniquePages = 2 * privatePages + shared;
    return [`${prefix} token`, [
      ["共享满页", `${shared} 页`, shared / (2 * perRequest)],
      ["两请求的私有页", `A ${privatePages} 页 · B ${privatePages} 页`, privatePages / perRequest],
      ["唯一物理页", `${uniquePages} 页 · ${uniquePages * pageSize} 槽`, uniquePages / (2 * perRequest)],
    ], `独立分配需要 6 页。共享后少用 ${shared} 页 · ${shared * pageSize} 槽。`];
  }

  function rrf(depth) {
    const scores = [[1, 3], [2, 1]].map(([lexical, semantic]) => {
      const first = 1 / (60 + lexical);
      const second = semantic <= depth ? 1 / (60 + semantic) : 0;
      return [first, second, first + second];
    });
    const cards = scores.map(([first, second, total], index) => [
      `文档 ${"AB"[index]}`,
      `关键词 ${first.toFixed(6)} + 语义 ${second.toFixed(6)} = ${total.toFixed(6)}`,
      total / (2 / 61),
    ]);
    const first = scores[0][2] > scores[1][2] ? "A" : "B";
    return [depth ? `前 ${depth} 名` : "不使用语义榜", cards, `两篇文档中 ${first} 排在前面。分项独立四舍五入。`];
  }

  function diffusion(draw) {
    const outcomes = [
      ["A", "[0.00, 0.42) · 42%", 0.42],
      ["B", "[0.42, 0.60) · 18%", 0.18],
      ["M", "[0.60, 1.00) · 40%", 0.40],
    ];
    const selected = draw < 0.42 ? "A" : draw < 0.60 ? "B" : "M";
    const shown = draw.toFixed(2);
    const cards = outcomes.map(card => [...card, false, card[0] === selected]);
    return [shown, cards, `u = ${shown} 落在 ${selected} 的区间，本步抽到 ${selected}。`];
  }

  function lora(rate) {
    const projection = -25 * rate;
    const format = value => (value === 0 ? "0.00" : value.toFixed(2).replace("-", "−"));
    return [rate.toFixed(2), [
      ["初始化 ∇A", "(0, 0)"],
      ["首步后 B′", `(${format(-3 * rate)}, ${format(-4 * rate)})ᵀ`],
      ["更新 B 后重算 ∇A", `(${format(projection)}, ${format(2 * projection)})`],
    ], `B′ᵀg = ${format(projection)}，乘上 xᵀ 得到 A 的梯度。`];
  }

  function render(demo, [value, cards, summary]) {
    demo.querySelector("output").value = value;
    const grid = document.createElement("div");
    grid.className = "demo-grid";
    for (const [title, description, fraction, overflow, selected] of cards) {
      const card = document.createElement("div");
      if (overflow) card.className = "demo-overflow";
      if (selected) card.className = "demo-selected";
      const heading = document.createElement("b");
      const body = document.createElement("p");
      heading.textContent = title;
      body.textContent = description;
      card.append(heading, body);
      if (fraction !== undefined) {
        const meter = document.createElement("meter");
        meter.value = fraction;
        meter.setAttribute("aria-hidden", "true");
        card.append(meter);
      }
      grid.append(card);
    }
    const result = document.createElement("p");
    result.className = "demo-summary";
    result.textContent = summary;
    demo.querySelector("[data-result]").replaceChildren(grid, result);
  }

  for (const demo of document.querySelectorAll(".mechanism-demo[data-demo]")) {
    const range = demo.querySelector('input[type="range"]');
    const calculate = { moe, kv, rrf, diffusion, lora }[demo.dataset.demo];
    const update = () => render(demo, calculate(range.valueAsNumber));
    update();
    range.closest("label").hidden = false;
    range.addEventListener("input", update);
  }
})();
