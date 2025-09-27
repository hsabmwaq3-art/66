// Mobile Navigation Toggle
document.addEventListener('DOMContentLoaded', function() {
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    
    hamburger.addEventListener('click', function() {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });
    
    // Close mobile menu when clicking on a link
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', () => {
            hamburger.classList.remove('active');
            navMenu.classList.remove('active');
        });
    });
});

// Smooth Scrolling for Navigation Links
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

// Header Scroll Effect
window.addEventListener('scroll', function() {
    const header = document.querySelector('.header');
    if (window.scrollY > 100) {
        header.style.background = 'rgba(255, 255, 255, 0.95)';
        header.style.backdropFilter = 'blur(10px)';
    } else {
        header.style.background = 'white';
        header.style.backdropFilter = 'none';
    }
});

// Contact Form Handling
const contactForm = document.querySelector('.contact-form form');
if (contactForm) {
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Get form data
        const formData = new FormData(this);
        const name = formData.get('name');
        const phone = formData.get('phone');
        const service = formData.get('service');
        const location = formData.get('location');
        const message = formData.get('message');
        
        // Validation
        if (!name || !phone || !service || !location) {
            showMessage('يرجى ملء جميع الحقول المطلوبة', 'error');
            return;
        }
        
        // Phone validation
        if (!isValidPhone(phone)) {
            showMessage('يرجى إدخال رقم هاتف صحيح', 'error');
            return;
        }
        
        // Create WhatsApp message
        const whatsappMessage = createWhatsAppMessage(name, phone, service, location, message);
        
        // Open WhatsApp
        window.open(`https://wa.me/971561309910?text=${encodeURIComponent(whatsappMessage)}`, '_blank');
        
        // Show success message
        showMessage('تم إرسال الطلب بنجاح! سيتم التواصل معك قريباً', 'success');
        
        // Reset form
        this.reset();
    });
}

// Phone validation function
function isValidPhone(phone) {
    const phoneRegex = /^(\+971|0)?[0-9]{9}$/;
    return phoneRegex.test(phone.replace(/\s/g, ''));
}

// Create WhatsApp message
function createWhatsAppMessage(name, phone, service, location, message) {
    const serviceNames = {
        'winch': 'خدمة الونش',
        'transport': 'نقل السيارات',
        'emergency': 'خدمات الطوارئ',
        'flatbed': 'شاحنة مسطحة'
    };
    
    return `
🚗 طلب خدمة جديد

👤 الاسم: ${name}
📱 رقم الهاتف: ${phone}
🔧 نوع الخدمة: ${serviceNames[service] || service}
📍 الموقع: ${location}
💬 التفاصيل: ${message || 'لا توجد تفاصيل إضافية'}

نرجو التواصل في أقرب وقت ممكن.
شكراً لكم.
    `.trim();
}

// Show message function
function showMessage(text, type) {
    // Remove existing messages
    const existingMessages = document.querySelectorAll('.success-message, .error-message');
    existingMessages.forEach(msg => msg.remove());
    
    // Create new message
    const messageDiv = document.createElement('div');
    messageDiv.className = type === 'success' ? 'success-message' : 'error-message';
    messageDiv.textContent = text;
    
    // Insert message after form
    const form = document.querySelector('.contact-form form');
    form.parentNode.insertBefore(messageDiv, form.nextSibling);
    
    // Remove message after 5 seconds
    setTimeout(() => {
        messageDiv.remove();
    }, 5000);
}

// Scroll to Top Button
const scrollToTop = document.createElement('button');
scrollToTop.innerHTML = '<i class="fas fa-chevron-up"></i>';
scrollToTop.className = 'scroll-to-top';
scrollToTop.style.cssText = `
    position: fixed;
    bottom: 160px;
    right: 20px;
    width: 50px;
    height: 50px;
    background: linear-gradient(135deg, #e74c3c, #c0392b);
    color: white;
    border: none;
    border-radius: 50%;
    cursor: pointer;
    font-size: 18px;
    opacity: 0;
    visibility: hidden;
    transition: all 0.3s ease;
    z-index: 999;
    box-shadow: 0 4px 15px rgba(231, 76, 60, 0.3);
`;

document.body.appendChild(scrollToTop);

window.addEventListener('scroll', function() {
    if (window.scrollY > 500) {
        scrollToTop.style.opacity = '1';
        scrollToTop.style.visibility = 'visible';
    } else {
        scrollToTop.style.opacity = '0';
        scrollToTop.style.visibility = 'hidden';
    }
});

scrollToTop.addEventListener('click', function() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
});

// Animation on Scroll
function animateOnScroll() {
    const elements = document.querySelectorAll('.service-card, .location-card, .contact-item');
    
    elements.forEach(element => {
        const elementTop = element.getBoundingClientRect().top;
        const elementVisible = 150;
        
        if (elementTop < window.innerHeight - elementVisible) {
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }
    });
}

// Initial setup for animation elements
document.addEventListener('DOMContentLoaded', function() {
    const elements = document.querySelectorAll('.service-card, .location-card, .contact-item');
    elements.forEach(element => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(30px)';
        element.style.transition = 'all 0.6s ease-out';
    });
});

window.addEventListener('scroll', animateOnScroll);

// Emergency Call Tracking
function trackEmergencyCall() {
    // Google Analytics event tracking (if GA is implemented)
    if (typeof gtag !== 'undefined') {
        gtag('event', 'emergency_call', {
            'event_category': 'engagement',
            'event_label': 'phone_call'
        });
    }
    
    // Console log for debugging
    console.log('Emergency call initiated');
}

// WhatsApp Click Tracking
function trackWhatsAppClick() {
    // Google Analytics event tracking (if GA is implemented)
    if (typeof gtag !== 'undefined') {
        gtag('event', 'whatsapp_click', {
            'event_category': 'engagement',
            'event_label': 'whatsapp_message'
        });
    }
    
    // Console log for debugging
    console.log('WhatsApp chat initiated');
}

// Add event listeners to phone and WhatsApp buttons
document.addEventListener('DOMContentLoaded', function() {
    // Phone buttons
    const phoneButtons = document.querySelectorAll('a[href^="tel:"]');
    phoneButtons.forEach(button => {
        button.addEventListener('click', trackEmergencyCall);
    });
    
    // WhatsApp buttons
    const whatsappButtons = document.querySelectorAll('a[href*="wa.me"]');
    whatsappButtons.forEach(button => {
        button.addEventListener('click', trackWhatsAppClick);
    });
});

// Loading Animation for Images
document.addEventListener('DOMContentLoaded', function() {
    const images = document.querySelectorAll('img');
    
    images.forEach(img => {
        img.addEventListener('load', function() {
            this.style.opacity = '1';
        });
        
        img.addEventListener('error', function() {
            this.style.display = 'none';
        });
        
        // Set initial styles
        img.style.opacity = '0';
        img.style.transition = 'opacity 0.3s ease';
    });
});

// Service Card Hover Effects
document.addEventListener('DOMContentLoaded', function() {
    const serviceCards = document.querySelectorAll('.service-card');
    
    serviceCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
});

// Location Card Interactive Effects
document.addEventListener('DOMContentLoaded', function() {
    const locationCards = document.querySelectorAll('.location-card');
    
    locationCards.forEach(card => {
        card.addEventListener('click', function() {
            const link = this.querySelector('.location-link');
            if (link) {
                window.location.href = link.href;
            }
        });
        
        // Add cursor pointer
        card.style.cursor = 'pointer';
    });
});

// Dropdown Menu Touch Support for Mobile
document.addEventListener('DOMContentLoaded', function() {
    const dropdowns = document.querySelectorAll('.dropdown');
    
    dropdowns.forEach(dropdown => {
        let touchStartY = 0;
        
        dropdown.addEventListener('touchstart', function(e) {
            touchStartY = e.touches[0].clientY;
        });
        
        dropdown.addEventListener('touchend', function(e) {
            const touchEndY = e.changedTouches[0].clientY;
            const touchDifference = Math.abs(touchEndY - touchStartY);
            
            // If it's a tap (not a scroll)
            if (touchDifference < 10) {
                const dropdownMenu = this.querySelector('.dropdown-menu');
                if (dropdownMenu.style.opacity === '1') {
                    dropdownMenu.style.opacity = '0';
                    dropdownMenu.style.visibility = 'hidden';
                } else {
                    dropdownMenu.style.opacity = '1';
                    dropdownMenu.style.visibility = 'visible';
                }
            }
        });
    });
});

// Auto-refresh WhatsApp and Phone buttons every minute to ensure they're working
setInterval(function() {
    const whatsappButtons = document.querySelectorAll('a[href*="wa.me"]');
    const phoneButtons = document.querySelectorAll('a[href^="tel:"]');
    
    // Refresh WhatsApp links
    whatsappButtons.forEach(button => {
        if (!button.href.includes('971561309910')) {
            button.href = 'https://wa.me/971561309910';
        }
    });
    
    // Refresh phone links
    phoneButtons.forEach(button => {
        if (!button.href.includes('971561309910')) {
            button.href = 'tel:+971561309910';
        }
    });
}, 60000); // Check every minute

// Error Handling for Network Issues
window.addEventListener('online', function() {
    showMessage('تم استعادة الاتصال بالإنترنت', 'success');
});

window.addEventListener('offline', function() {
    showMessage('تم قطع الاتصال بالإنترنت. يرجى المحاولة لاحقاً', 'error');
});

// Console welcome message
console.log(`
🚗 مرحباً بكم في موقع خدمات نقل السيارات الإمارات
📱 للطوارئ: 0561309910
💬 واتساب: https://wa.me/971561309910
🌐 نخدم جميع إمارات الدولة على مدار الساعة
`);