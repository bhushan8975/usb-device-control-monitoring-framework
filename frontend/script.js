async function loadDashboardData(){

    const response = await fetch("http://127.0.0.1:5000/dashboard-data");

    const data = await response.json();

    document.getElementById("connected").innerText =
    data.connected_devices;

    document.getElementById("blocked").innerText =
    data.blocked_devices;

    document.getElementById("alerts").innerText =
    data.alerts;

    document.getElementById("files").innerText =
    data.files_audited;
}

async function loadLogs(){

    const response = await fetch("http://127.0.0.1:5000/logs");

    const logs = await response.json();

    document.getElementById("logs-box").innerHTML =
    logs.join("<br>");

    const latestLog = logs[logs.length - 1];

    if(latestLog.includes("BLOCKED")){

        document.getElementById("alert-box").innerHTML =
        "🚨 Unauthorized USB Device Detected";

        document.getElementById("alert-box").style.background =
        "#7f1d1d";
    }

    else{

        document.getElementById("alert-box").innerHTML =
        "✅ System Secure";

        document.getElementById("alert-box").style.background =
        "#14532d";
    }
}

loadDashboardData();
loadLogs();

setInterval(loadDashboardData, 3000);
setInterval(loadLogs, 3000);