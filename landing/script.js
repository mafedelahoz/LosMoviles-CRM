// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Navbar background on scroll
const navbar = document.querySelector('.navbar');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.style.boxShadow = '0 4px 30px rgba(0, 0, 0, 0.15)';
    } else {
        navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.08)';
    }
});

// Mobile menu toggle
const navToggle = document.getElementById('navToggle');
const navLinks = document.querySelector('.nav-links');

navToggle.addEventListener('click', () => {
    navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
    if (navLinks.style.display === 'flex') {
        navLinks.style.position = 'absolute';
        navLinks.style.top = '100%';
        navLinks.style.left = '0';
        navLinks.style.right = '0';
        navLinks.style.flexDirection = 'column';
        navLinks.style.background = 'white';
        navLinks.style.padding = '2rem';
        navLinks.style.boxShadow = '0 10px 30px rgba(0,0,0,0.1)';
    }
});

// Counter animation
const animateCounter = (element, target) => {
    let current = 0;
    const increment = target / 100;
    const duration = 2000;
    const stepTime = duration / 100;
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target.toLocaleString();
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current).toLocaleString();
        }
    }, stepTime);
};

// Intersection Observer for stats
const statsObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const statNumbers = entry.target.querySelectorAll('.stat-number');
            statNumbers.forEach(stat => {
                const target = parseInt(stat.dataset.target);
                animateCounter(stat, target);
            });
            statsObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.5 });

const statsSection = document.querySelector('.stats');
if (statsSection) {
    statsObserver.observe(statsSection);
}

// FAQ accordion
const faqItems = document.querySelectorAll('.faq-item');

faqItems.forEach(item => {
    const question = item.querySelector('.faq-question');
    
    question.addEventListener('click', () => {
        const isActive = item.classList.contains('active');
        
        // Close all items
        faqItems.forEach(faqItem => {
            faqItem.classList.remove('active');
        });
        
        // Open clicked item if it wasn't active
        if (!isActive) {
            item.classList.add('active');
        }
    });
});

// Scroll animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const scrollObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Animate elements on scroll
const animateOnScroll = document.querySelectorAll('.feature-card, .advantage-item, .team-content, .faq-item');
animateOnScroll.forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'all 0.6s ease';
    scrollObserver.observe(el);
});

// Scroll indicator
const scrollIndicator = document.querySelector('.scroll-indicator');
if (scrollIndicator) {
    scrollIndicator.addEventListener('click', () => {
        const featuresSection = document.querySelector('#servicios');
        if (featuresSection) {
            featuresSection.scrollIntoView({ behavior: 'smooth' });
        }
    });
}

// Button hover effects
const buttons = document.querySelectorAll('.btn');
buttons.forEach(btn => {
    btn.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-3px)';
    });
    
    btn.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});

// Add loading animation
window.addEventListener('load', () => {
    document.body.style.opacity = '0';
    setTimeout(() => {
        document.body.style.transition = 'opacity 0.5s ease';
        document.body.style.opacity = '1';
    }, 100);
});

// Parallax effect on hero
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero-content');
    if (hero) {
        hero.style.transform = `translateY(${scrolled * 0.3}px)`;
        hero.style.opacity = 1 - scrolled / 500;
    }
});

// CTA button actions
document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('click', function(e) {
        if (!this.getAttribute('href') || this.getAttribute('href') === '#') {
            e.preventDefault();
            
            // Create ripple effect
            const ripple = document.createElement('span');
            ripple.style.position = 'absolute';
            ripple.style.borderRadius = '50%';
            ripple.style.background = 'rgba(255, 255, 255, 0.5)';
            ripple.style.width = ripple.style.height = '100px';
            ripple.style.marginLeft = '-50px';
            ripple.style.marginTop = '-50px';
            ripple.style.animation = 'ripple 0.6s ease-out';
            
            const rect = this.getBoundingClientRect();
            ripple.style.left = e.clientX - rect.left + 'px';
            ripple.style.top = e.clientY - rect.top + 'px';
            
            this.style.position = 'relative';
            this.style.overflow = 'hidden';
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
            
            // Show alert (replace with actual action)
            setTimeout(() => {
                alert('¡Gracias por tu interés! Pronto nos pondremos en contacto contigo.');
            }, 300);
        }
    });
});

// Add ripple animation to stylesheet dynamically
const style = document.createElement('style');
style.textContent = `
    @keyframes ripple {
        from {
            opacity: 1;
            transform: scale(0);
        }
        to {
            opacity: 0;
            transform: scale(4);
        }
    }
`;
document.head.appendChild(style);

// Chat Widget functionality
const chatFloatBtn = document.getElementById('chatFloatBtn');
const chatWidget = document.getElementById('chatWidget');
const chatCloseBtn = document.getElementById('chatCloseBtn');
const chatInput = document.getElementById('chatInput');
const chatSendBtn = document.getElementById('chatSendBtn');
const chatBody = document.querySelector('.chat-widget-body');

const CHAT_API_URL = 'http://localhost:5001/api/chat';

// Toggle chat widget
chatFloatBtn.addEventListener('click', () => {
    chatWidget.classList.add('active');
    chatFloatBtn.style.display = 'none';
    chatInput.focus();
    
    // Remove notification badge
    const notification = document.querySelector('.chat-notification');
    if (notification) {
        notification.style.display = 'none';
    }
});

chatCloseBtn.addEventListener('click', () => {
    chatWidget.classList.remove('active');
    chatFloatBtn.style.display = 'flex';
});

// Show typing indicator
function showTypingIndicator() {
    const typingHTML = `
        <div class="chat-message bot-message typing-indicator" id="typingIndicator">
            <div class="message-avatar">
                <i class="fas fa-robot"></i>
            </div>
            <div class="message-content">
                <div class="typing-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    `;
    const quickReplies = document.querySelector('.chat-quick-replies');
    if (quickReplies) {
        quickReplies.insertAdjacentHTML('beforebegin', typingHTML);
    } else {
        chatBody.insertAdjacentHTML('beforeend', typingHTML);
    }
    chatBody.scrollTop = chatBody.scrollHeight;
}

// Remove typing indicator
function removeTypingIndicator() {
    const typingIndicator = document.getElementById('typingIndicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}

// Send message to Groq API
async function sendMessageToGroq(message) {
    try {
        const response = await fetch(CHAT_API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        if (!response.ok) {
            throw new Error('Error en la respuesta del servidor');
        }
        
        const data = await response.json();
        
        // Si se guardó en el CRM, mostrar notificación
        if (data.crm_saved) {
            showCRMNotification();
        }
        
        return data.response;
        
    } catch (error) {
        console.error('Error al enviar mensaje:', error);
        return 'Lo siento, hubo un error al procesar tu mensaje. Por favor intenta nuevamente o contacta con nuestro equipo al +57 300 123 4567 📞';
    }
}

// Show notification when data is saved to CRM
function showCRMNotification() {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 25px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        z-index: 10000;
        animation: slideInRight 0.3s ease-out;
        display: flex;
        align-items: center;
        gap: 10px;
        font-size: 14px;
    `;
    notification.innerHTML = `
        <i class="fas fa-check-circle" style="font-size: 20px;"></i>
        <span><strong>¡Registro exitoso!</strong> Tus datos han sido guardados correctamente.</span>
    `;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

// Send message function
async function sendMessage() {
    const message = chatInput.value.trim();
    if (message === '') return;
    
    // Disable input while processing
    chatInput.disabled = true;
    chatSendBtn.disabled = true;
    
    // Add user message
    const userMessageHTML = `
        <div class="chat-message user-message">
            <div class="message-avatar">
                <i class="fas fa-user"></i>
            </div>
            <div class="message-content">
                <p>${escapeHtml(message)}</p>
                <span class="message-time">Ahora</span>
            </div>
        </div>
    `;
    
    // Insert before quick replies or at the end of chat body
    const quickReplies = document.querySelector('.chat-quick-replies');
    if (quickReplies) {
        quickReplies.insertAdjacentHTML('beforebegin', userMessageHTML);
        quickReplies.remove();
    } else {
        chatBody.insertAdjacentHTML('beforeend', userMessageHTML);
    }
    
    // Clear input
    chatInput.value = '';
    
    // Auto scroll to bottom
    chatBody.scrollTop = chatBody.scrollHeight;
    
    // Show typing indicator
    showTypingIndicator();
    
    // Get response from Groq
    const botResponse = await sendMessageToGroq(message);
    
    // Remove typing indicator
    removeTypingIndicator();
    
    // Add bot response
    const botMessageHTML = `
        <div class="chat-message bot-message">
            <div class="message-avatar">
                <i class="fas fa-robot"></i>
            </div>
            <div class="message-content">
                <p>${formatBotMessage(botResponse)}</p>
                <span class="message-time">Ahora</span>
            </div>
        </div>
    `;
    chatBody.insertAdjacentHTML('beforeend', botMessageHTML);
    chatBody.scrollTop = chatBody.scrollHeight;
    
    // Re-enable input
    chatInput.disabled = false;
    chatSendBtn.disabled = false;
    chatInput.focus();
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Format bot message (preserve line breaks)
function formatBotMessage(text) {
    return escapeHtml(text).replace(/\n/g, '<br>');
}

// Send message on button click
chatSendBtn.addEventListener('click', sendMessage);

// Send message on Enter key
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Quick reply buttons
const quickReplyButtons = document.querySelectorAll('.quick-reply-btn');
quickReplyButtons.forEach(btn => {
    btn.addEventListener('click', function() {
        const text = this.textContent.trim();
        chatInput.value = text;
        sendMessage();
    });
});

// Show chat notification after 5 seconds
setTimeout(() => {
    const notification = document.querySelector('.chat-notification');
    if (notification && !chatWidget.classList.contains('active')) {
        notification.style.display = 'flex';
        
        // Pulse animation
        chatFloatBtn.style.animation = 'pulse-chat 1s infinite';
    }
}, 5000);

console.log('🚀 Los Móviles - Landing Page cargada correctamente');
