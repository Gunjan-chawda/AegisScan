// D:\AegisScan\advance\static\script.js

document.addEventListener('DOMContentLoaded', () => {
    // Get all the new element IDs
    const scanBtn = document.getElementById('scan-btn');
    const targetInput = document.getElementById('target-input');
    const scanTypeSelect = document.getElementById('scan-type-select');
    const resultsContainer = document.getElementById('results-container');
    const spinner = document.getElementById('spinner');
    const reportCard = document.getElementById('report-card');
    const downloadLink = document.getElementById('download-link');

    scanBtn.addEventListener('click', () => {
        const target = targetInput.value;
        const scanType = scanTypeSelect.value;

        if (!target) {
            alert('Please enter a target IP or domain.');
            return;
        }

        // 1. Reset UI for a new scan
        reportCard.classList.add('d-none'); // Hide old report button
        spinner.classList.remove('d-none'); // Show spinner
        scanBtn.disabled = true;
        scanBtn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Scanning...';
        
        // Smart Loading Message
        let loadingMessage = "[+] Scan in progress...";
        if (scanType === '3') {
            loadingMessage += "\n[i] This is a comprehensive scan and may take several minutes. Please be patient.";
        } else if (scanType === '2') {
            loadingMessage += "\n[i] This is a standard scan and may take a moment.";
        }
        resultsContainer.innerText = loadingMessage;

        // 2. Send the scan request
        fetch('/scan', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                target: target,
                scan_type: scanType 
            }) 
        })
        .then(response => response.json())
        .then(data => {
            // 3. Got the response
            spinner.classList.add('d-none'); // Hide spinner
            
            if (data.results) {
                resultsContainer.innerText = data.results.join('\n');
            } else if (data.error) {
                resultsContainer.innerText = 'Error: ' + data.error;
            } else {
                resultsContainer.innerText = 'An unknown error occurred.';
            }

            // 4. Check for the PDF link
            if (data.pdf_url) {
                downloadLink.href = data.pdf_url; // Set the download link
                reportCard.classList.remove('d-none'); // Make the report card visible
            }
        })
        .catch(error => {
            spinner.classList.add('d-none');
            resultsContainer.innerText = 'A network error occurred: ' + error;
            console.error('Error:', error);
        })
        .finally(() => {
            // 5. Always re-enable the button
            scanBtn.disabled = false;
            scanBtn.innerHTML = 'Start Scan';
        });
    });
});