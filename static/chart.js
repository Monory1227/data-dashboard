new Chart(document.getElementById("chart"), {
  type: "line",
  data: {
    labels: times,
    datasets: [{ label: "Temperature (°F)", data: temps }]
  }
});