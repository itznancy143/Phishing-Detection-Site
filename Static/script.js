// ==================== Global Variables ====================
let analysisHistory = [];
const MAX_HISTORY_ITEMS = 10;

// ==================== DOM Elements ====================
const urlInput = document.getElementById('urlInput');
const resultsContainer = document.getElementById('resultsContainer');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const findingsContainer = document.getElementById('findingsContainer');
const recommendationsContainer = document.getElementById('recommendationsContainer');
const historyContainer = document.getElementById('historyContainer');
const riskBar = document.getElementById('riskBar');
const riskValue = document.getElementById('riskValue');
const resultStatus = document.getElementById('resultStatus');
const classificationText = document.getElementById('classificationText');

// ==================== Initialization ====================
document.addEventListener('DOMContentLoaded', () => {
    loadHistoryFromStorage();
    updateHistoryDisplay();
});

// ==================== Main Analysis Function ====================
async function analyzeInput() {
    const input = urlInput.value.trim();

    if (!input) {
        showError('Please enter a URL or email content to analyze');
        return;
    }

    // Hide previous results and show spinner
    resultsContainer.classList.add('hidden');
    errorMessage.classList.add('hidden');
    loadingSpinner.classList.remove('hidden');

    try {
        // Simulate API call (replace with actual backend call)
        const analysisResult = await performAnalysis(input);

        // Hide spinner and display results
        loadingSpinner.classList.add('hidden');
        displayResults(analysisResult, input);

        // Add to history
        addToHistory(input, analysisResult);
    } catch (error) {
        loadingSpinner.classList.add('hidden');
        showError(error.message || 'An error occurred during analysis');
    }
}

// ==================== Analysis Logic ====================
async function performAnalysis(input) {
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1500));

    // Analyze the input
    const isUrl = isValidUrl(input);
    const riskScore = calculateRiskScore(input, isUrl);
    const findings = extractFindings(input, isUrl);
    const classification = classifyRisk(riskScore);

    return {
        input,
        isUrl,
        riskScore,
        findings,
        classification,
        timestamp: new Date()
    };
}

// ==================== URL Validation ====================
function isValidUrl(input) {
    try {
        new URL(input);
        return true;
    } catch {
        return false;
    }
}

// ==================== Risk Score Calculation ====================
function calculateRiskScore(input, isUrl) {
    let score = 0;
    const lowerInput = input.toLowerCase();

    // URL-based checks
    if (isUrl) {
        const url = new URL(input);
        const domain = url.hostname;

        // Check for suspicious domains
        if (isSuspiciousDomain(domain)) score += 30;
        if (domain.includes('test') || domain.includes('temp')) score += 15;
        if (domain.length > 50) score += 10;

        // Check for IP addresses
        if (/\d+\.\d+\.\d+\.\d+/.test(domain)) score += 25;

        // Check for suspicious TLDs
        if (hasSuspiciousTld(domain)) score += 20;

        // Check for HTTPS
        if (url.protocol !== 'https:') score += 15;

        // Check for unusual ports
        if (url.port && !['80', '443'].includes(url.port)) score += 10;

        // Check for suspicious path parameters
        if (url.search.length > 200) score += 10;
    } else {
        // Email/text-based checks
        const urgencyKeywords = ['urgent', 'immediately', 'verify', 'confirm', 'update', 'suspended', 'locked', 'blocked'];
        const suspiciousKeywords = ['paypal', 'amazon', 'apple', 'microsoft', 'bank', 'confirm password', 'credit card', 'ssn', 'bank account'];

        const urgencyMatches = urgencyKeywords.filter(kw => lowerInput.includes(kw)).length;
        const suspiciousMatches = suspiciousKeywords.filter(kw => lowerInput.includes(kw)).length;

        score += urgencyMatches * 10;
        score += suspiciousMatches * 12;

        // Check for poor grammar indicators
        if (hasGrammarIssues(input)) score += 15;

        // Check for generic greetings
        if (hasGenericGreeting(input)) score += 10;

        // Check for link requests
        if (lowerInput.includes('click') || lowerInput.includes('link')) score += 8;
    }

    return Math.min(score, 100);
}

// ==================== Helper Functions ====================
function isSuspiciousDomain(domain) {
    const suspiciousDomains = [
        'paypa1.com', 'amaz0n.com', 'appl3.com', 'micros0ft.com',
        'bank-secure.com', 'verify-account.com', 'confirm-identity.com'
    ];

    return suspiciousDomains.some(suspicious => {
        // Check for similar domains with character substitution
        const similar = levenshteinDistance(domain, suspicious) < 3;
        return similar || domain === suspicious;
    });
}

function hasSuspiciousTld(domain) {
    const suspiciousTlds = ['.tk', '.ml', '.ga', '.cf', '.xyz', '.top', '.win', '.download'];
    return suspiciousTlds.some(tld => domain.endsWith(tld));
}

function hasGrammarIssues(text) {
    const grammarPatterns = [
        /\b[A-Z]{2,}\b.*\b[A-Z]{2,}\b/, // Excessive caps
        /\s{2,}/, // Multiple spaces
        /[!]{2,}/, // Multiple exclamation marks
        /[?]{2,}/, // Multiple question marks
    ];

    return grammarPatterns.some(pattern => pattern.test(text));
}

function hasGenericGreeting(text) {
    const genericGreetings = ['dear customer', 'dear user', 'dear valued customer', 'hello there'];
    return genericGreetings.some(greeting => text.toLowerCase().includes(greeting));
}

function levenshteinDistance(a, b) {
    const matrix = Array(b.length + 1).fill(null).map(() => Array(a.length + 1).fill(0));

    for (let i = 0; i <= a.length; i++) matrix[0][i] = i;
    for (let j = 0; j <= b.length; j++) matrix[j][0] = j;

    for (let j = 1; j <= b.length; j++) {
        for (let i = 1; i <= a.length; i++) {
            if (a[i - 1] === b[j - 1]) {
                matrix[j][i] = matrix[j - 1][i - 1];
            } else {
                matrix[j][i] = Math.min(
                    matrix[j - 1][i - 1] + 1,
                    matrix[j][i - 1] + 1,
                    matrix[j - 1][i] + 1
                );
            }
        }
    }

    return matrix[b.length][a.length];
}

// ==================== Risk Classification ====================
function classifyRisk(score) {
    if (score < 30) return 'SAFE';
    if (score < 60) return 'SUSPICIOUS';
    return 'DANGEROUS';
}

// ==================== Extract Findings ====================
function extractFindings(input, isUrl) {
    const findings = [];

    if (isUrl) {
        try {
            const url = new URL(input);
            const domain = url.hostname;

            // Domain checks
            if (url.protocol === 'https:') {
                findings.push({ type: 'positive', text: '✓ Uses HTTPS encryption' });
            } else {
                findings.push({ type: 'negative', text: '✗ Does not use HTTPS encryption' });
            }

            // Age check
            if (isNewDomain(domain)) {
                findings.push({ type: 'negative', text: '✗ Domain appears to be recently registered' });
            }

            // Typosquatting check
            if (isSuspiciousDomain(domain)) {
                findings.push({ type: 'negative', text: '✗ Domain name resembles popular service (typosquatting)' });
            }

            // IP address check
            if (/\d+\.\d+\.\d+\.\d+/.test(domain)) {
                findings.push({ type: 'negative', text: '✗ URL uses IP address instead of domain name' });
            }

            // Port check
            if (url.port && !['80', '443'].includes(url.port)) {
                findings.push({ type: 'negative', text: `✗ Uses non-standard port: ${url.port}` });
            }

            // Path analysis
            if (url.search.length > 200) {
                findings.push({ type: 'negative', text: '✗ URL contains excessive query parameters' });
            } else {
                findings.push({ type: 'positive', text: '✓ URL structure appears normal' });
            }
        } catch (e) {
            findings.push({ type: 'negative', text: '✗ Invalid URL format detected' });
        }
    } else {
        // Email content analysis
        const lowerInput = input.toLowerCase();

        // Check for urgency tactics
        if (/urgent|immediately|within|hours|confirm|verify|update/i.test(input)) {
            findings.push({ type: 'negative', text: '⚠️ Contains urgency tactics (common in phishing)' });
        } else {
            findings.push({ type: 'positive', text: '✓ Does not contain artificial urgency' });
        }

        // Check for personal info requests
        if (/password|ssn|credit card|bank account|pin|cvv/i.test(input)) {
            findings.push({ type: 'negative', text: '⚠️ Requests sensitive personal information' });
        }

        // Check for generic greetings
        if (/dear customer|dear user|hello there/i.test(input)) {
            findings.push({ type: 'negative', text: '⚠️ Uses generic greeting instead of name' });
        } else {
            findings.push({ type: 'positive', text: '✓ Uses personalized greeting' });
        }

        // Check spelling
        if (hasGrammarIssues(input)) {
            findings.push({ type: 'negative', text: '⚠️ Contains spelling or grammar errors' });
        } else {
            findings.push({ type: 'positive', text: '✓ Grammar and spelling appear correct' });
        }

        // Check for attachment mentions
        if (/attachment|document|file|download/i.test(input)) {
            findings.push({ type: 'negative', text: '⚠️ Contains reference to attachments or downloads' });
        }
    }

    return findings;
}

function isNewDomain(domain) {
    // Simulate domain age check (in real scenario, use WHOIS data)
    const newDomainKeywords = ['new', 'temp', 'test'];
    return newDomainKeywords.some(keyword => domain.includes(keyword));
}

// ==================== Display Results ====================
function displayResults(result, originalInput) {
    const { riskScore, findings, classification } = result;

    // Update risk score visualization
    updateRiskMeter(riskScore);

    // Update classification badge
    updateClassificationBadge(classification);

    // Update findings
    displayFindings(findings);

    // Generate recommendations
    const recommendations = generateRecommendations(result);
    displayRecommendations(recommendations);

    // Show results container
    resultsContainer.classList.remove('hidden');
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function updateRiskMeter(score) {
    riskValue.textContent = score + '%';
    
    // Update progress bar
    riskBar.style.width = score + '%';
    
    // Update color based on score
    if (score < 30) {
        riskBar.style.background = 'linear-gradient(90deg, #22c55e, #16a34a)';
    } else if (score < 60) {
        riskBar.style.background = 'linear-gradient(90deg, #f59e0b, #d97706)';
    } else {
        riskBar.style.background = 'linear-gradient(90deg, #ef4444, #dc2626)';
    }
}

function updateClassificationBadge(classification) {
    classificationText.textContent = classification;
    
    // Remove all status classes
    resultStatus.className = 'status-badge';
    
    // Add appropriate class
    if (classification === 'SAFE') {
        resultStatus.classList.add('safe');
        resultStatus.textContent = '✓ Safe';
    } else if (classification === 'SUSPICIOUS') {
        resultStatus.classList.add('warning');
        resultStatus.textContent = '⚠️ Suspicious';
    } else {
        resultStatus.classList.add('danger');
        resultStatus.textContent = '✗ Dangerous';
    }
}

function displayFindings(findings) {
    findingsContainer.innerHTML = '';
    
    findings.forEach(finding => {
        const div = document.createElement('div');
        div.className = `finding-item ${finding.type}`;
        div.textContent = finding.text;
        findingsContainer.appendChild(div);
    });
}

function displayRecommendations(recommendations) {
    recommendationsContainer.innerHTML = '';
    
    recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        recommendationsContainer.appendChild(li);
    });
}

// ==================== Generate Recommendations ====================
function generateRecommendations(result) {
    const { riskScore, classification, isUrl } = result;
    const recommendations = [];

    if (classification === 'SAFE') {
        recommendations.push('This appears to be a legitimate URL or email');
        recommendations.push('However, always verify the sender through another channel');
    } else if (classification === 'SUSPICIOUS') {
        recommendations.push('Proceed with caution when visiting this URL or responding to this email');
        recommendations.push('Do not enter any personal information');
        recommendations.push('Verify the sender through official contact information');
        recommendations.push('Check for typos or unusual characters in the domain');
    } else {
        recommendations.push('⛔ DO NOT visit this URL or click any links');
        recommendations.push('⛔ DO NOT download any attachments');
        recommendations.push('⛔ DO NOT respond with personal information');
        recommendations.push('Report this email as spam or phishing');
        recommendations.push('Delete the email immediately');
        recommendations.push('Contact your IT department or email provider');
    }

    recommendations.push('Learn more about phishing tactics and how to protect yourself');

    return recommendations;
}

// ==================== History Management ====================
function addToHistory(input, result) {
    const historyItem = {
        input: input.substring(0, 50) + (input.length > 50 ? '...' : ''),
        fullInput: input,
        classification: result.classification,
        riskScore: result.riskScore,
        timestamp: new Date().toLocaleTimeString()
    };

    analysisHistory.unshift(historyItem);
    
    // Keep only last 10 items
    if (analysisHistory.length > MAX_HISTORY_ITEMS) {
        analysisHistory.pop();
    }

    saveHistoryToStorage();
    updateHistoryDisplay();
}

function updateHistoryDisplay() {
    historyContainer.innerHTML = '';

    if (analysisHistory.length === 0) {
        historyContainer.innerHTML = '<p class="empty-state">No analysis history yet. Start by analyzing a URL or email.</p>';
        return;
    }

    analysisHistory.forEach((item, index) => {
        const div = document.createElement('div');
        div.className = 'history-item';

        const statusClass = item.classification === 'SAFE' ? 'safe' : 
                           item.classification === 'SUSPICIOUS' ? 'warning' : 'danger';

        div.innerHTML = `
            <div class="history-item-content">
                <div class="history-item-url">${escapeHtml(item.input)}</div>
                <div class="history-item-time">${item.timestamp}</div>
            </div>
            <span class="history-item-status ${statusClass}">${item.classification}</span>
        `;

        div.addEventListener('click', () => {
            urlInput.value = item.fullInput;
            urlInput.scrollIntoView({ behavior: 'smooth' });
        });

        historyContainer.appendChild(div);
    });
}

function saveHistoryToStorage() {
    try {
        localStorage.setItem('phishingHistory', JSON.stringify(analysisHistory));
    } catch (e) {
        console.warn('Could not save history to localStorage:', e);
    }
}

function loadHistoryFromStorage() {
    try {
        const stored = localStorage.getItem('phishingHistory');
        if (stored) {
            analysisHistory = JSON.parse(stored);
        }
    } catch (e) {
        console.warn('Could not load history from localStorage:', e);
        analysisHistory = [];
    }
}

// ==================== Utility Functions ====================
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
    resultsContainer.classList.add('hidden');
    loadingSpinner.classList.add('hidden');
    
    setTimeout(() => {
        errorMessage.classList.add('hidden');
    }, 5000);
}

function clearResults() {
    resultsContainer.classList.add('hidden');
    urlInput.value = '';
    urlInput.focus();
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ==================== Login Page Functions ====================
function handleLogin(event) {
    event.preventDefault();
    
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;
    const loginError = document.getElementById('loginError');

    if (!username || !password) {
        showLoginError('Please fill in all fields', loginError);
        return;
    }

    if (password.length < 6) {
        showLoginError('Password must be at least 6 characters', loginError);
        return;
    }

    // Simulate login (replace with actual backend authentication)
    const loginBtn = event.target.querySelector('button[type="submit"]');
    loginBtn.disabled = true;
    loginBtn.textContent = 'Logging in...';

    setTimeout(() => {
        // In a real application, validate credentials with backend
        if (username && password) {
            loginError.classList.add('hidden');
            // Redirect to dashboard
            window.location.href = '/dashboard';
        } else {
            showLoginError('Invalid username or password', loginError);
            loginBtn.disabled = false;
            loginBtn.textContent = 'Login';
        }
    }, 1000);
}

function showLoginError(message, errorElement) {
    errorElement.textContent = message;
    errorElement.classList.remove('hidden');
}

function togglePassword() {
    const passwordInput = document.getElementById('password');
    const toggleBtn = document.querySelector('.toggle-password');

    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        toggleBtn.textContent = '🙈';
    } else {
        passwordInput.type = 'password';
        toggleBtn.textContent = '👁️';
    }
}

function goToSignup() {
    window.location.href = '/signup';
}

function logout() {
    if (confirm('Are you sure you want to logout?')) {
        window.location.href = '/logout';
    }
}

// ==================== Keyboard Shortcuts ====================
document.addEventListener('keydown', (event) => {
    // Ctrl/Cmd + Enter to analyze
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
        const urlInput = document.getElementById('urlInput');
        if (urlInput && document.activeElement === urlInput) {
            analyzeInput();
        }
    }

    // Escape to clear results
    if (event.key === 'Escape') {
        const resultsContainer = document.getElementById('resultsContainer');
        if (resultsContainer && !resultsContainer.classList.contains('hidden')) {
            clearResults();
        }
    }
});

// ==================== Export for testing ==================== 
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        calculateRiskScore,
        classifyRisk,
        isSuspiciousDomain,
        hasSuspiciousTld,
        hasGrammarIssues,
        isNewDomain
    };
}
