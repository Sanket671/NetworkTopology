// Replace your entire script.js with this enhanced version

document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generateBtn');
    const exportBtn = document.getElementById('exportBtn');
    const devicesInput = document.getElementById('devices');
    const errorMessage = document.getElementById('errorMessage');
    const resultContainer = document.getElementById('result');
    const resultTitle = document.getElementById('resultTitle');
    const topologyImage = document.getElementById('topologyImage');

    generateBtn.addEventListener('click', generateTopology);
    exportBtn.addEventListener('click', exportImage);

    async function generateTopology() {
        const numDevices = parseInt(devicesInput.value);
        const topologyType = document.querySelector('input[name="topology"]:checked').value;

        // Validation
        if (isNaN(numDevices) || numDevices < 1 || numDevices > 20) {
            showError('Please enter a valid number of devices between 1 and 20.');
            return;
        }

        // Show loading state
        generateBtn.textContent = 'Analyzing...';
        generateBtn.disabled = true;
        generateBtn.classList.add('loading');
        hideError();

        try {
            // Generate topology visualization
            const topologyResponse = await fetch('/generate_topology', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    devices: numDevices,
                    topology: topologyType
                })
            });

            const topologyData = await topologyResponse.json();

            if (topologyData.success) {
                // Get advanced analysis
                const analysisResponse = await fetch('/analyze_network', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        devices: numDevices,
                        topology: topologyType
                    })
                });

                const analysisData = await analysisResponse.json();

                if (analysisData.success) {
                    displayResult(topologyData, analysisData);
                } else {
                    showError(analysisData.error || 'Analysis failed.');
                }
            } else {
                showError(topologyData.error || 'An error occurred while generating the topology.');
            }
        } catch (error) {
            showError('Network error: ' + error.message);
        } finally {
            generateBtn.textContent = 'Generate & Analyze';
            generateBtn.disabled = false;
            generateBtn.classList.remove('loading');
        }
    }

    function displayResult(topologyData, analysisData) {
        const topologyName = topologyData.topology.charAt(0).toUpperCase() + topologyData.topology.slice(1);
        resultTitle.textContent = `${topologyName} Topology - ${topologyData.devices} Devices`;
        topologyImage.src = topologyData.image;
        topologyImage.alt = `${topologyData.topology} topology with ${topologyData.devices} devices`;
        resultContainer.style.display = 'block';
        
        // Display advanced analysis
        displayPerformanceMetrics(analysisData.performance);
        displayCostAnalysis(analysisData.cost_analysis);
        displayFailureAnalysis(analysisData.failure_scenarios);
        displayRecommendation(analysisData.recommendation);
        
        // Scroll to result
        resultContainer.scrollIntoView({ behavior: 'smooth' });
    }

    function displayPerformanceMetrics(metrics) {
        const container = document.getElementById('performanceMetrics');
        container.innerHTML = `
            <div class="metric-card">
                <div class="metric-value">${metrics.latency}</div>
                <div class="metric-label">Latency</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${metrics.reliability}</div>
                <div class="metric-label">Reliability</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${metrics.scalability}</div>
                <div class="metric-label">Scalability</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${metrics.cost}</div>
                <div class="metric-label">Cost Level</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${metrics.connections}</div>
                <div class="metric-label">Connections</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${metrics.cables_required}</div>
                <div class="metric-label">Cables Required</div>
            </div>
        `;
    }

    function displayCostAnalysis(costData) {
        const container = document.getElementById('costAnalysis');
        container.innerHTML = `
            <div class="cost-item">
                <div class="cost-amount">$${costData.total_cost}</div>
                <div class="cost-label">Total Estimated Cost</div>
            </div>
            <div class="cost-item">
                <div class="cost-amount">$${costData.device_cost}</div>
                <div class="cost-label">Device Cost</div>
            </div>
            <div class="cost-item">
                <div class="cost-amount">$${costData.cabling_cost}</div>
                <div class="cost-label">Cabling Cost</div>
            </div>
            <div class="cost-item">
                <div class="cost-amount">$${costData.installation_cost}</div>
                <div class="cost-label">Installation Cost</div>
            </div>
            <div class="cost-item">
                <div class="cost-amount">${costData.total_cable_meters}m</div>
                <div class="cost-label">Total Cable Length</div>
            </div>
        `;
    }

    function displayFailureAnalysis(failureScenarios) {
        const container = document.getElementById('failureAnalysis');
        container.innerHTML = failureScenarios.map(scenario => `
            <div class="failure-scenario ${getScenarioClass(scenario.description)}">
                <strong>Failure: ${scenario.component.toUpperCase()}</strong>
                <p>${scenario.description}</p>
            </div>
        `).join('');
    }

    function displayRecommendation(recommendation) {
        const container = document.getElementById('expertRecommendation');
        container.textContent = recommendation;
    }

    function getScenarioClass(description) {
        if (description.includes('ALL devices')) return '';
        if (description.includes('remains fully functional')) return 'success';
        return 'warning';
    }

    async function exportImage() {
        const imageSrc = topologyImage.src;
        
        if (!imageSrc || imageSrc === '') {
            showError('No topology image to export. Please generate a topology first.');
            return;
        }

        try {
            // Show exporting state
            exportBtn.textContent = 'Exporting...';
            exportBtn.disabled = true;

            const response = await fetch('/export_image', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    image: imageSrc
                })
            });

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.style.display = 'none';
                a.href = url;
                a.download = 'network_topology_analysis.png';
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
            } else {
                const errorData = await response.json();
                showError(errorData.error || 'Failed to export image.');
            }
        } catch (error) {
            showError('Export error: ' + error.message);
        } finally {
            exportBtn.textContent = 'Export as PNG';
            exportBtn.disabled = false;
        }
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.style.display = 'block';
        resultContainer.style.display = 'none';
        
        // Scroll to error message
        errorMessage.scrollIntoView({ behavior: 'smooth' });
    }

    function hideError() {
        errorMessage.style.display = 'none';
    }

    // Enter key support for devices input
    devicesInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            generateTopology();
        }
    });

    // Auto-generate on page load with default values
    setTimeout(() => {
        generateTopology();
    }, 500);
});