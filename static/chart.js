new Chart(document.getElementById("chart"), {
  type: "line",
  data: {
    labels: times,
    datasets: [{ label: "Temperature (°F)", data: temps }]
  }
});

new Chart(document.getElementById("market"), {
  type: "line",
  data: {
    labels: dates,
    datasets: [{ label: "SPY Daily Close", data: closes }]
  }
});