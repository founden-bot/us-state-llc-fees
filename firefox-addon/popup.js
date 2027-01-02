(function () {
  const UTM = "?utm_source=firefox_addon&utm_medium=extension&utm_campaign=jan2027_llc_calc";
  const states = window.LLC_STATES || [];
  let entity = "llc";
  let currentCode = "WY";

  const sel = document.getElementById("stateSelect");
  const btnLlc = document.getElementById("btnLlc");
  const btnCorp = document.getElementById("btnCorp");
  const alertBox = document.getElementById("alertBox");
  const kpiY1 = document.getElementById("kpiY1");
  const kpiYr = document.getElementById("kpiYr");
  const kpi5y = document.getElementById("kpi5y");
  const breakdown = document.getElementById("breakdown");
  const linkState = document.getElementById("linkState");
  const linkAgents = document.getElementById("linkAgents");
  const linkMailbox = document.getElementById("linkMailbox");
  const link5472 = document.getElementById("link5472");
  const cheapestList = document.getElementById("cheapestList");

  function fmt(n) {
    if (n == null) return "Not confirmed";
    return "$" + (Number.isInteger(n) ? n.toLocaleString("en-US") : n.toFixed(2));
  }

  function addRow(label, value) {
    const div = document.createElement("div");
    div.className = "row";
    const dt = document.createElement("dt");
    dt.textContent = label;
    const dd = document.createElement("dd");
    dd.textContent = value;
    div.appendChild(dt);
    div.appendChild(dd);
    breakdown.appendChild(div);
  }

  function render() {
    const st = states.find((s) => s.code === currentCode) || states[0];
    if (!st) return;
    const d = st[entity];
    sel.value = st.code;

    kpiY1.textContent = d.complete ? fmt(d.firstYear) : "Incomplete";
    kpiYr.textContent = d.yearly != null ? fmt(d.yearly) + "/yr" : "Not confirmed";
    kpi5y.textContent = d.complete ? fmt(d.fiveYear) : "Incomplete";

    if (d.publication) {
      alertBox.textContent = st.name + " requires a newspaper publication notice priced by local papers, so totals are left incomplete.";
      alertBox.classList.remove("hidden");
    } else if (st.code === "CA" && entity === "llc") {
      alertBox.textContent = "California's first-year LLC annual tax is $400 for LLCs starting in 2027-2029 ($800/yr after).";
      alertBox.classList.remove("hidden");
    } else if (st.code === "WY") {
      alertBox.textContent = "Wyoming: $100 online filing + $60 minimum annual report. Check llcformation.cc/wyoming-secretary-of-state-down for current filing status.";
      alertBox.classList.remove("hidden");
    } else {
      alertBox.classList.add("hidden");
    }

    breakdown.textContent = "";
    if (d.before > 0) addRow("Required prior filing", fmt(d.before));
    addRow(entity === "llc" ? "State LLC filing fee" : "State C-corp filing fee", fmt(d.formation));
    if (d.initial > 0) addRow("Initial filing after formation", fmt(d.initial));
    if (d.reportFreq === "none") {
      addRow("State report", "$0 (none required)");
    } else {
      addRow("State report (" + d.reportFreq + ")", fmt(d.report));
    }
    if (d.tax > 0) {
      if (d.taxFirstYear != null && d.taxFirstYear !== d.tax) {
        addRow("State minimum tax", fmt(d.taxFirstYear) + " yr 1 / " + fmt(d.tax) + " after");
      } else {
        addRow("State minimum tax", fmt(d.tax) + "/yr");
      }
    }
    addRow("Official source verified", st.readOn);

    linkState.href = "https://llcformation.cc/states/" + st.slug + UTM;
    linkState.textContent = "Compare " + st.name + " " + (entity === "llc" ? "LLC" : "C-Corp") + " Services";
    linkAgents.href = "https://llcformation.cc/registered-agents/" + st.slug + UTM;
    linkMailbox.href = "https://llcformation.cc/non-us-founders/us-business-address" + UTM;
    link5472.href = "https://llcformation.cc/form-5472-generator" + UTM;
  }

  states.forEach((st) => {
    const opt = document.createElement("option");
    opt.value = st.code;
    opt.textContent = st.name + " (" + st.code + ")";
    sel.appendChild(opt);
  });

  const cheapest = states
    .filter((s) => s.llc.complete && s.llc.fiveYear != null)
    .sort((a, b) => a.llc.fiveYear - b.llc.fiveYear)
    .slice(0, 5);
  cheapest.forEach((st) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "chip";
    b.textContent = st.code + " " + fmt(st.llc.fiveYear);
    b.addEventListener("click", () => {
      entity = "llc";
      btnLlc.classList.add("active");
      btnCorp.classList.remove("active");
      currentCode = st.code;
      render();
    });
    cheapestList.appendChild(b);
  });

  sel.addEventListener("change", () => {
    currentCode = sel.value;
    render();
  });
  btnLlc.addEventListener("click", () => {
    entity = "llc";
    btnLlc.classList.add("active");
    btnCorp.classList.remove("active");
    render();
  });
  btnCorp.addEventListener("click", () => {
    entity = "corp";
    btnCorp.classList.add("active");
    btnLlc.classList.remove("active");
    render();
  });

  render();
})();
