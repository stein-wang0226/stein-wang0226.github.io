function updateKlExample(example) {
  const slider = example.querySelector("input");
  const probability = slider.valueAsNumber;
  const gradients = [
    probability * (1 - probability) * (Math.log(probability) - Math.log1p(-probability)),
    probability - 0.5,
  ];
  example.querySelector("output").value = probability.toFixed(2);
  example.querySelectorAll("[data-gradient]").forEach((label, index) => {
    const gradient = gradients[index];
    label.textContent = (gradient > 0 ? "+" : "") + gradient.toFixed(4);
  });
  example.querySelectorAll("meter").forEach((meter, index) => {
    meter.value = Math.abs(gradients[index]);
  });
}

for (const example of document.querySelectorAll(".posttraining-demo")) {
  const select = example.querySelector("select");
  const control = select ?? example.querySelector("input");
  function render() {
    if (select) {
      example.querySelectorAll("[data-example]").forEach((panel, index) => {
        panel.hidden = index !== select.selectedIndex;
      });
      return;
    }
    updateKlExample(example);
  }
  render();
  control.closest("label").hidden = false;
  control.addEventListener(select ? "change" : "input", render);
}
