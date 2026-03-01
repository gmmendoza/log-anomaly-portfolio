document.addEventListener('DOMContentLoaded', () => {

    const statProcessed = document.getElementById('stat-processed');
    const statWarnings = document.getElementById('stat-warnings');
    const statErrors = document.getElementById('stat-errors');
    const statAnomalies = document.getElementById('stat-anomalies');

    const logContainer = document.getElementById('log-container');
    const alertsContainer = document.getElementById('alerts-container');

    // Animate numbers
    function animateValue(obj, start, end, duration) {
        if (start === end) return;
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            obj.innerHTML = Math.floor(progress * (end - start) + start);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }

    let currentStats = {
        processed: 0,
        warnings: 0,
        errors: 0,
        anomalies: 0
    };

    // Regex for UI parsing
    const logPattern = /^\[(.*?)\] (INFO|WARN|ERROR) (.*)$/;

    function formatLogLine(line) {
        const match = line.match(logPattern);
        if (match) {
            const [_, time, level, msg] = match;
            return `<div class="log-line">
                <span class="log-time">[${time}]</span> 
                <span class="log-level-${level}">${level}</span> 
                <span class="log-msg">${escapeHtml(msg)}</span>
            </div>`;
        }
        return `<div class="log-line">${escapeHtml(line)}</div>`;
    }

    function escapeHtml(unsafe) {
        return unsafe
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }

    function fetchStats() {
        fetch('/api/stats')
            .then(response => response.json())
            .then(data => {
                // Update numbers
                if (data.processed !== currentStats.processed) animateValue(statProcessed, currentStats.processed, data.processed, 500);
                if (data.warnings !== currentStats.warnings) animateValue(statWarnings, currentStats.warnings, data.warnings, 500);
                if (data.errors !== currentStats.errors) animateValue(statErrors, currentStats.errors, data.errors, 500);

                if (data.anomalies !== currentStats.anomalies) {
                    statAnomalies.textContent = data.anomalies;
                    // Pulse animation
                    statAnomalies.parentElement.style.transform = 'scale(1.05)';
                    setTimeout(() => statAnomalies.parentElement.style.transform = 'scale(1)', 300);
                }

                currentStats = {
                    processed: data.processed,
                    warnings: data.warnings,
                    errors: data.errors,
                    anomalies: data.anomalies
                };

                // Update Terminal
                if (data.logs && data.logs.length > 0) {
                    logContainer.innerHTML = data.logs.map(formatLogLine).join('');
                } else {
                    logContainer.innerHTML = '<div class="log-line log-time">Esperando logs del servidor...</div>';
                }

                // Update Alerts
                if (data.alerts && data.alerts.length > 0) {
                    alertsContainer.innerHTML = data.alerts.map(a => `
                        <div class="alert-item">
                            <span class="alert-time">[${a.time}]</span>
                            <span class="alert-msg">${escapeHtml(a.message)}</span>
                        </div>
                    `).join('');
                } else {
                    alertsContainer.innerHTML = '<div class="empty-state">No se detectaron anomalías. El sistema está estable.</div>';
                }
            })
            .catch(error => console.error('Error fetching stats:', error));
    }

    // Poll every 1 second
    setInterval(fetchStats, 1000);
    fetchStats(); // initial fetch
});
