document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        credit_score: document.getElementById('credit_score').value,
        geography: document.getElementById('geography').value,
        gender: document.getElementById('gender').value,
        age: document.getElementById('age').value,
        tenure: document.getElementById('tenure').value,
        balance: document.getElementById('balance').value,
        num_of_products: document.getElementById('num_of_products').value,
        has_cr_card: document.getElementById('has_cr_card').value,
        is_active_member: document.getElementById('is_active_member').value,
        estimated_salary: document.getElementById('estimated_salary').value
    };

    const submitBtn = e.target.querySelector('button');
    const originalBtnText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span>Processing...</span>';
    submitBtn.disabled = true;

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        const result = await response.json();
        
        if (result.success) {
            showResult(result);
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        console.error('Fetch error:', error);
        alert('An error occurred while connecting to the server.');
    } finally {
        submitBtn.innerHTML = originalBtnText;
        submitBtn.disabled = false;
    }
});

function showResult(data) {
    const resultCard = document.getElementById('resultCard');
    const statusIcon = document.getElementById('statusIcon');
    const predictionText = document.getElementById('predictionText');
    const probBar = document.getElementById('probBar');
    const probabilityText = document.getElementById('probabilityText');
    const messageText = document.getElementById('messageText');

    resultCard.classList.remove('hidden');
    
    const probPercent = (data.probability * 100).toFixed(1);
    probabilityText.innerText = `Churn Probability: ${probPercent}%`;
    probBar.style.width = `${probPercent}%`;

    if (data.prediction === 1) {
        statusIcon.innerHTML = '⚠️';
        statusIcon.className = 'status-icon status-danger';
        predictionText.innerText = 'High Risk';
        predictionText.style.color = '#ef4444';
        probBar.style.backgroundColor = '#ef4444';
        messageText.innerText = 'This customer shows patterns typical of those likely to leave the bank. Proactive retention measures are recommended.';
    } else {
        statusIcon.innerHTML = '✅';
        statusIcon.className = 'status-icon status-safe';
        predictionText.innerText = 'Low Risk';
        predictionText.style.color = '#10b981';
        probBar.style.backgroundColor = '#10b981';
        messageText.innerText = 'This customer is likely to stay. Maintain current engagement levels and service quality.';
    }

    resultCard.scrollIntoView({ behavior: 'smooth' });
}

function resetForm() {
    document.getElementById('predictionForm').reset();
    document.getElementById('resultCard').classList.add('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
