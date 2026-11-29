(() => {
  const demo = document.querySelector(".rl-clipping");
  if (!demo) return;

  const slider = demo.querySelector('input[type="range"]');
  const advantage = demo.querySelector("select");
  const output = demo.querySelector("output");
  const rows = demo.querySelectorAll("[data-low]");

  function renderCell(ratio, value, lower, upper, label, precision) {
    const boundary = value > 0 ? upper : lower;
    const distance = (ratio - boundary) * value;
    const state = Math.abs(distance) < 1e-12 ? "edge"
      : distance > 0 ? "flat" : value > 0 ? "up" : "down";
    const status = { edge: "折点", flat: "裁剪 · 平坦", up: "↑ 上调", down: "↓ 下调" };
    const cell = document.createElement("div");
    cell.dataset.state = state;
    cell.textContent = `${label} · ${ratio.toFixed(precision)} · ${status[state]}`;
    return cell;
  }

  function render() {
    const ratios = [slider.valueAsNumber, 0.96, 1];
    const sequenceRatio = Math.exp(ratios.reduce((sum, ratio) => sum + Math.log(ratio), 0) / ratios.length);
    const value = Number(advantage.value);
    output.value = ratios[0].toFixed(2);
    for (const row of rows) {
      const lower = Number(row.dataset.low);
      const upper = Number(row.dataset.high);
      const cells = row.hasAttribute("data-sequence")
        ? [renderCell(sequenceRatio, value, lower, upper, "几何平均比率", 4)]
        : ratios.map((ratio, index) => renderCell(ratio, value, lower, upper, `Token ${index + 1}`, 2));
      row.querySelector(".rl-clipping-cells").replaceChildren(...cells);
    }
  }

  render();
  demo.hidden = false;
  slider.addEventListener("input", render);
  advantage.addEventListener("change", render);
})();
