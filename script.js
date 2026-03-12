/**
 * IdeaForge AI - Application Logic
 */

// --- Session Management ---
const checkAuth = () => {
    const session = localStorage.getItem('ideaforge_session');
    const currentPage = window.location.pathname.split('/').pop();

    if (!session && (currentPage === 'dashboard.html' || currentPage === 'idea.html')) {
        window.location.href = 'index.html';
    } else if (session && (currentPage === 'index.html' || currentPage === '')) {
        window.location.href = 'dashboard.html';
    }

    if (session && document.getElementById('userEmail')) {
        document.getElementById('userEmail').textContent = JSON.parse(session).email;
    }
};

const logout = () => {
    localStorage.removeItem('ideaforge_session');
    window.location.href = 'index.html';
};

// --- AI Generation Engine Data ---
const aiContext = {
    taglines: [
        "Revolutionizing the way we think about [Industry].",
        "Empowering [Target] through [Tech].",
        "The future of [Industry] is here.",
        "Smart [Industry] solutions for a changing world.",
        "Seamlessly integrating [Tech] into [Industry].",
        "Next-generation [Industry] platform."
    ],
    features: {
        "Artificial Intelligence": [
            "Predictive behavior analysis",
            "Real-time NLP processing",
            "Automated decision algorithms",
            "Deep learning optimization",
            "Computer vision integration"
        ],
        "Blockchain": [
            "Decentralized ledger security",
            "Smart contract automation",
            "Immutable transaction history",
            "Tokenized asset management",
            "Peer-to-peer verification"
        ],
        "Cloud Computing": [
            "Serverless architecture scaling",
            "High-availability data syncing",
            "Edge computing optimization",
            "Global distributed infrastructure",
            "Elastice resource allocation"
        ],
        "IoT": [
            "Real-time sensor monitoring",
            "Interconnected hardware ecosystem",
            "Remote automated controls",
            "Predictive maintenance alerts",
            "Smart environment integration"
        ],
        "Data Analytics": [
            "Advanced pattern recognition",
            "Visual data storytelling",
            "Big data processing engine",
            "Metric-driven insights",
            "Interactive dashboard reporting"
        ],
        "Mobile Apps": [
            "Cross-platform synchronization",
            "Intuitive gesture-based UI",
            "Offline module accessibility",
            "Push notification engagement",
            "Location-based services integration"
        ]
    },
    revenueModels: [
        "SaaS Subscription (Monthly/Annual)",
        "Usage-Based Transaction Fees",
        "Premium API Licensing",
        "B2B Enterprise Contracts",
        "Freemium with In-App Microtransactions",
        "Performance-based Commission"
    ],
    marketPotentials: [
        "Projected to capture 15% of the [Market] market within 3 years.",
        "Targeting a multibillion-dollar [Market] opportunity.",
        "High growth potential in the rapidly expanding [Industry] sector.",
        "Dominating the [Market] niche through technological superiority.",
        "Scalable model with expansion paths into adjacent sectors."
    ]
};

const startupPrefixes = ["Aether", "Synthetix", "Cogni", "Velo", "Lumina", "Zenith", "Fractal", "Nebula", "Ortho", "Apex"];
const startupSuffixes = ["Node", "Sphere", "Logic", "Grid", "Base", "Core", "Stream", "Link", "Sync", "Path"];

// --- Idea Generation Logic ---
const generateIdea = (problem, industry, target, tech, market) => {
    const prefix = startupPrefixes[Math.floor(Math.random() * startupPrefixes.length)];
    const suffix = startupSuffixes[Math.floor(Math.random() * startupSuffixes.length)];
    const name = `${prefix}${suffix}`;

    const tagline = aiContext.taglines[Math.floor(Math.random() * aiContext.taglines.length)]
        .replace("[Industry]", industry)
        .replace("[Target]", target)
        .replace("[Tech]", tech);

    const problemStatement = problem || `Existing solutions in ${industry} for ${target} are outdated and lack efficiency.`;

    const solution = `A ${tech}-powered ecosystem designed specifically for ${industry}, automating complex tasks for ${target}.`;

    // Get 3-5 random features for the tech
    const techFeatures = aiContext.features[tech] || ["Custom AI automation", "Advanced data security", "Scalable cloud core"];
    const featureCount = Math.floor(Math.random() * 2) + 3; // 3 to 4
    const selectedFeatures = [...techFeatures].sort(() => 0.5 - Math.random()).slice(0, featureCount);

    const revenue = aiContext.revenueModels[Math.floor(Math.random() * aiContext.revenueModels.length)];

    const potential = aiContext.marketPotentials[Math.floor(Math.random() * aiContext.marketPotentials.length)]
        .replace("[Market]", market)
        .replace("[Industry]", industry);

    return {
        id: Date.now(),
        name,
        tagline,
        problem: problemStatement,
        solution,
        features: selectedFeatures,
        target,
        tech,
        industry,
        market,
        revenue,
        potential,
        timestamp: new Date().toLocaleString()
    };
};

// --- View Rendering ---
const renderRecentIdeas = () => {
    const recentGrid = document.getElementById('recentIdeasGrid');
    if (!recentGrid) return;

    const savedIdeas = JSON.parse(localStorage.getItem('ideaforge_ideas') || '[]');
    recentGrid.innerHTML = '';

    if (savedIdeas.length === 0) {
        recentGrid.innerHTML = '<p class="subtitle">No saved ideas yet. Start generating!</p>';
        return;
    }

    savedIdeas.reverse().slice(0, 6).forEach(idea => {
        const card = document.createElement('div');
        card.className = 'mini-card';
        card.innerHTML = `
            <h4>${idea.name}</h4>
            <span class="tag">${idea.industry}</span>
            <p>${idea.tagline}</p>
        `;
        card.onclick = () => {
            localStorage.setItem('ideaforge_current_idea', JSON.stringify(idea));
            window.location.href = 'idea.html';
        };
        recentGrid.appendChild(card);
    });
};

const renderGeneratedIdea = (idea) => {
    const resultSection = document.getElementById('resultsSection');
    const ideaResult = document.getElementById('ideaResult');
    const loader = document.getElementById('loader');

    resultSection.classList.remove('hidden');
    loader.classList.remove('hidden');
    ideaResult.classList.add('hidden');

    // Scroll to results
    resultSection.scrollIntoView({ behavior: 'smooth' });

    setTimeout(() => {
        loader.classList.add('hidden');
        ideaResult.classList.remove('hidden');
        ideaResult.innerHTML = `
            <div class="idea-header">
                <h2>${idea.name}</h2>
                <p class="tagline" style="color: var(--accent); font-style: italic; margin-bottom: 1rem; font-size: 1.1rem;">"${idea.tagline}"</p>
                <div class="idea-tags">
                    <span class="tag">${idea.industry}</span>
                    <span class="tag">${idea.tech}</span>
                    <span class="tag">${idea.market}</span>
                </div>
            </div>
            
            <div class="idea-content">
                <div class="idea-grid">
                    <div class="idea-item">
                        <h4>Problem Statement</h4>
                        <p>${idea.problem}</p>
                    </div>
                   <div class="idea-item">
                        <h4>AI-Based Solution</h4>
                        <p>${idea.solution}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Target Users</h4>
                        <p>${idea.target}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Technology Stack</h4>
                        <p>${idea.tech}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Revenue Model</h4>
                        <p>${idea.revenue}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Market Potential</h4>
                        <p>${idea.potential}</p>
                    </div>
                </div>
                
                <div style="margin-top: 2rem;">
                    <h4>Key Strategic Features</h4>
                    <ul class="feature-list" style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem 1rem;">
                        ${idea.features.map(f => `<li>${f}</li>`).join('')}
                    </ul>
                </div>
            </div>
            
            <div class="button-row" style="margin-top: 2.5rem; gap: 1.5rem;">
                <button id="saveIdeaBtn" class="btn btn-primary" style="width: auto;">Save Idea</button>
                <button id="viewDetailsBtn" class="btn btn-secondary" style="width: auto;">View Full Details</button>
            </div>
        `;

        document.getElementById('saveIdeaBtn').onclick = () => {
            const saved = JSON.parse(localStorage.getItem('ideaforge_ideas') || '[]');
            // Check for duplicates
            if (saved.some(s => s.name === idea.name)) {
                alert('This idea is already saved.');
                return;
            }
            saved.push(idea);
            localStorage.setItem('ideaforge_ideas', JSON.stringify(saved));
            alert('Idea saved successfully!');
            renderRecentIdeas();
        };

        document.getElementById('viewDetailsBtn').onclick = () => {
            localStorage.setItem('ideaforge_current_idea', JSON.stringify(idea));
            window.location.href = 'idea.html';
        };
    }, 2000);
};

const renderIdeaDetails = () => {
    const container = document.getElementById('fullIdeaContainer');
    if (!container) return;

    const idea = JSON.parse(localStorage.getItem('ideaforge_current_idea'));
    if (!idea) {
        container.innerHTML = '<div class="glass-card"><h2>No idea found.</h2></div>';
        return;
    }

    container.innerHTML = `
        <div class="glass-card" style="animation: slideUp 0.6s ease-out;">
            <div class="detail-header" style="text-align: center; margin-bottom: 3rem;">
                <h1 style="font-size: 3rem; margin-bottom: 0.5rem; background: var(--primary-gradient); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;">${idea.name}</h1>
                <p style="font-size: 1.25rem; color: var(--accent);">"${idea.tagline}"</p>
                <div class="idea-tags" style="justify-content: center; margin-top: 1rem;">
                    <span class="tag">${idea.industry}</span>
                    <span class="tag">${idea.tech}</span>
                    <span class="tag">${idea.market}</span>
                    <span class="tag">Generated on ${idea.timestamp.split(',')[0]}</span>
                </div>
            </div>
            
            <div class="idea-content">
                <div class="idea-grid">
                    <div class="idea-item">
                        <h4>Problem Definition</h4>
                        <p>${idea.problem}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Proposed AI Solution</h4>
                        <p>${idea.solution}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Primary Target Users</h4>
                        <p>${idea.target}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Technology Stack</h4>
                        <p>${idea.tech} & Cloud Infrastructure</p>
                    </div>
                    <div class="idea-item">
                        <h4>Monetization/Revenue Model</h4>
                        <p>${idea.revenue}</p>
                    </div>
                    <div class="idea-item">
                        <h4>Market Opportunity</h4>
                        <p>${idea.potential}</p>
                    </div>
                </div>

                <div style="margin-top: 2rem;">
                    <h4>Key Product Features</h4>
                    <ul class="feature-list" style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem 2rem;">
                        ${idea.features.map(f => `<li>${f}</li>`).join('')}
                    </ul>
                </div>
            </div>
        </div>
    `;
};

// --- Event Listeners & Initialize ---
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();

    // Login Form
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.onsubmit = (e) => {
            e.preventDefault();
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;

            if (!email || !password) {
                alert('Please fill in both fields.');
                return;
            }

            localStorage.setItem('ideaforge_session', JSON.stringify({ email, loginTime: Date.now() }));
            window.location.href = 'dashboard.html';
        };
    }

    // Generator logic
    const generateBtn = document.getElementById('generateBtn');
    if (generateBtn) {
        generateBtn.onclick = async () => {
            const problem = document.getElementById('interestInput').value;
            const industry = document.getElementById('industrySelect').value;
            const target = document.getElementById('targetUsersSelect').value;
            const tech = document.getElementById('techSelect').value;
            const market = document.getElementById('marketSelect').value;

            const resultSection = document.getElementById('resultsSection');
            const ideaResult = document.getElementById('ideaResult');
            const loader = document.getElementById('loader');

            resultSection.classList.remove('hidden');
            loader.classList.remove('hidden');
            ideaResult.classList.add('hidden');
            resultSection.scrollIntoView({ behavior: 'smooth' });

            try {
                const response = await fetch('http://localhost:5000/api/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ problem, industry, target, tech, market })
                });

                if (!response.ok) throw new Error('Backend generation failed');

                const newIdea = await response.json();
                renderGeneratedIdea(newIdea);
            } catch (error) {
                console.error('Error generating idea:', error);
                alert('Connection to AI Engine failed. Please ensure the backend server is running.');
                loader.classList.add('hidden');
            }
        };
        renderRecentIdeas();
    }

    // Details page
    if (window.location.pathname.includes('idea.html')) {
        renderIdeaDetails();

        const saveToFavorites = document.getElementById('saveToFavorites');
        if (saveToFavorites) {
            saveToFavorites.onclick = () => {
                const idea = JSON.parse(localStorage.getItem('ideaforge_current_idea'));
                if (!idea) return;

                const saved = JSON.parse(localStorage.getItem('ideaforge_ideas') || '[]');
                if (!saved.some(s => s.name === idea.name)) {
                    saved.push(idea);
                    localStorage.setItem('ideaforge_ideas', JSON.stringify(saved));
                }
                alert('Idea added to favorites!');
            };
        }
    }

    // Logout
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.onclick = logout;
    }
});
