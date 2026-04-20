document.addEventListener('DOMContentLoaded', () => {
    
    // Highlight active nav link
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-hover');
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Form Submission Logic
    const shortenForm = document.getElementById('shorten-form');
    if (shortenForm) {
        shortenForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const urlInput = document.getElementById('long-url').value;
            const expiryValue = document.getElementById('expiry').value;
            const submitBtn = shortenForm.querySelector('.submit-btn');
            const spinner = submitBtn.querySelector('.spinner-border');
            const btnText = submitBtn.querySelector('span');
            
            const resultContainer = document.getElementById('result-container');
            const errorContainer = document.getElementById('error-container');
            const shortUrlOutput = document.getElementById('short-url-output');
            
            // Reset UI
            resultContainer.classList.add('d-none');
            errorContainer.classList.add('d-none');
            document.getElementById('qr-container').classList.add('d-none');
            
            // Show Loading State
            submitBtn.disabled = true;
            spinner.classList.remove('d-none');
            btnText.textContent = "Processing...";
            
            try {
                // API Call
                let payload = { url: urlInput };
                if (expiryValue !== 'never') {
                    payload.expiry = expiryValue;
                }
                
                const response = await fetch('/api/shorten', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(payload)
                });
                
                const data = await response.json();
                
                if (!response.ok) {
                    throw new Error(data.error || 'Failed to shorten URL');
                }
                
                // Success State
                shortUrlOutput.value = data.short_url;
                resultContainer.classList.remove('d-none');
                
            } catch (error) {
                // Error State
                errorContainer.textContent = `<i class="fa-solid fa-triangle-exclamation me-2"></i> ${error.message}`;
                errorContainer.innerHTML = `<i class="fa-solid fa-triangle-exclamation me-2"></i> ${error.message}`;
                errorContainer.classList.remove('d-none');
            } finally {
                // Remove Loading State
                submitBtn.disabled = false;
                spinner.classList.add('d-none');
                btnText.textContent = "Shorten URL";
            }
        });
    }

    // Copy to Clipboard
    const copyBtn = document.getElementById('copy-btn');
    if (copyBtn) {
        copyBtn.addEventListener('click', () => {
            const copyText = document.getElementById('short-url-output');
            copyText.select();
            copyText.setSelectionRange(0, 99999); // For mobile devices
            
            navigator.clipboard.writeText(copyText.value)
                .then(() => {
                    const originalHTML = copyBtn.innerHTML;
                    copyBtn.innerHTML = '<i class="fa-solid fa-check me-2"></i>Copied!';
                    copyBtn.classList.replace('btn-primary', 'btn-success');
                    
                    setTimeout(() => {
                        copyBtn.innerHTML = originalHTML;
                        copyBtn.classList.replace('btn-success', 'btn-primary');
                    }, 2000);
                })
                .catch(err => {
                    console.error('Failed to copy: ', err);
                });
        });
    }
    
    // QR Code Generation Logic
    const qrBtn = document.getElementById('qr-btn');
    if (qrBtn) {
        // Initialize bootstrap tooltip
        new bootstrap.Tooltip(qrBtn);
        
        qrBtn.addEventListener('click', () => {
            const shortUrl = document.getElementById('short-url-output').value;
            const qrContainer = document.getElementById('qr-container');
            const qrImage = document.getElementById('qr-image');
            
            if (shortUrl) {
                // Using quickchart.io for reliable QR code generation
                const qrUrl = `https://quickchart.io/qr?text=${encodeURIComponent(shortUrl)}&size=150&margin=1`;
                qrImage.src = qrUrl;
                
                // Toggle display
                if (qrContainer.classList.contains('d-none')) {
                    qrContainer.classList.remove('d-none');
                } else {
                    qrContainer.classList.add('d-none');
                }
            }
        });
    }
});
