const API_URL = "/api/sensors";

// Temperature Chart

const temperatureChart = new Chart(
  document.getElementById("temperatureChart"),
  {
    type: "line",

    data: {
      labels: [],
      datasets: [
        {
          label: "Temperature",
          data: [],
          borderColor: "#168779",
          backgroundColor: "rgba(22, 135, 121, 0.1)",
          fill: true,
          tension: 0.4,
        },
      ],
    },

    options: {
      responsive: true,
      maintainAspectRatio: false,

      scales: {
        y: {
          title: {
            display: true,
            text: "Temperature (°C)",
          },
        },
      },
    },
  },
);

// Humidity Chart

const humidityChart = new Chart(document.getElementById("humidityChart"), {
  type: "line",

  data: {
    labels: [],
    datasets: [
      {
        label: "Humidity",
        data: [],
        borderColor: "#2986bd",
        backgroundColor: "rgba(41, 134, 189, 0.1)",
        fill: true,
        tension: 0.4,
      },
    ],
  },

  options: {
    responsive: true,
    maintainAspectRatio: false,

    scales: {
      y: {
        min: 0,
        max: 100,
        title: {
          display: true,
          text: "Humidity (%)",
        },
      },
    },
  },
});

// Update current sensor values

function updateSensorCards(reading) {
  document.getElementById("temperature").textContent = Number(
    reading.temperature,
  ).toFixed(1);

  document.getElementById("humidity").textContent = Number(
    reading.humidity,
  ).toFixed(1);

  document.getElementById("dataSource").textContent =
    reading.source.toUpperCase();

  document.getElementById("lastUpdated").textContent = new Date(
    reading.timestamp,
  ).toLocaleString();
}

// Update device status

function updateDeviceStatus(isOnline) {
  const statusDot = document.getElementById("statusDot");

  const deviceStatus = document.getElementById("deviceStatus");

  statusDot.className = isOnline ? "status-dot online" : "status-dot offline";

  deviceStatus.textContent = isOnline ? "Connected" : "Disconnected";
}

// Fetch latest reading

async function fetchLatestData() {
  try {
    const response = await fetch(`${API_URL}/latest`);

    if (!response.ok) {
      throw new Error("No sensor data available");
    }

    const reading = await response.json();

    updateSensorCards(reading);

    updateDeviceStatus(true);
  } catch (error) {
    console.error("Latest data error:", error);

    updateDeviceStatus(false);
  }
}

// Fetch historical readings

async function fetchHistory() {
  try {
    const response = await fetch(`${API_URL}/history?limit=30`);

    if (!response.ok) {
      throw new Error("Unable to fetch history");
    }

    const readings = await response.json();

    // Backend returns newest first.
    // Reverse to display oldest first.

    readings.reverse();

    const labels = readings.map((reading) =>
      new Date(reading.timestamp).toLocaleTimeString(),
    );

    const temperatures = readings.map((reading) => reading.temperature);

    const humidities = readings.map((reading) => reading.humidity);

    temperatureChart.data.labels = labels;

    temperatureChart.data.datasets[0].data = temperatures;

    temperatureChart.update("none");

    humidityChart.data.labels = labels;

    humidityChart.data.datasets[0].data = humidities;

    humidityChart.update("none");
  } catch (error) {
    console.error("History error:", error);
  }
}

// Automatically refresh dashboard

async function refreshDashboard() {
  await fetchLatestData();

  await fetchHistory();
}

// Initial load

refreshDashboard();

// Refresh every 2 seconds

setInterval(refreshDashboard, 2000);
