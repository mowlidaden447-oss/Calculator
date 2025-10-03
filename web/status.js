/**
 * GitHub Actions Status Checker
 * Checks the deployment status and updates the UI
 */

class DeploymentStatus {
    constructor() {
        this.repository = 'mowlidaden447-oss/Calculator'; // Update with your repository
        this.apiUrl = `https://api.github.com/repos/${this.repository}/actions/runs`;
        this.statusElement = document.getElementById('testStatus');
        this.lastCheck = null;
    }

    async checkStatus() {
        try {
            const response = await fetch(this.apiUrl);
            const data = await response.json();
            
            if (data.workflow_runs && data.workflow_runs.length > 0) {
                const latestRun = data.workflow_runs[0];
                this.updateStatus(latestRun);
            }
        } catch (error) {
            console.log('Status check failed:', error);
            this.setStatus('unknown', 'Status Unknown');
        }
    }

    updateStatus(run) {
        const status = run.status;
        const conclusion = run.conclusion;
        
        if (status === 'completed') {
            if (conclusion === 'success') {
                this.setStatus('passing', 'All Tests Passing');
            } else if (conclusion === 'failure') {
                this.setStatus('failing', 'Tests Failing');
            } else {
                this.setStatus('unknown', 'Tests Cancelled');
            }
        } else if (status === 'in_progress') {
            this.setStatus('running', 'Tests Running...');
        } else {
            this.setStatus('unknown', 'Status Unknown');
        }
    }

    setStatus(type, text) {
        if (this.statusElement) {
            this.statusElement.textContent = text;
            this.statusElement.className = `status ${type}`;
        }
    }

    startPolling(interval = 30000) {
        // Check immediately
        this.checkStatus();
        
        // Then check every 30 seconds
        setInterval(() => {
            this.checkStatus();
        }, interval);
    }
}

// Initialize status checker when page loads
document.addEventListener('DOMContentLoaded', () => {
    const statusChecker = new DeploymentStatus();
    statusChecker.startPolling();
});
