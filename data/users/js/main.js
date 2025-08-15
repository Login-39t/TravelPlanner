/**
 * Travel Planner Pro - Enhanced Main JavaScript File
 * Professional animations, interactions, and utilities
 */

// Global app object with enhanced features
window.TravelPlannerPro = {
    version: '2.0.0',
    debug: false,

    // Initialize the application
    init: function() {
        console.log('🚀 Travel Planner Pro v' + this.version + ' initialized');
        this.setupGlobalEventListeners();
        this.initializeComponents();
        this.initializeAnimations();
        this.setupScrollAnimations();
        this.setupParallaxEffects();
    },

    // Setup global event listeners
    setupGlobalEventListeners: function() {
        // Handle flash message auto-dismiss
        this.setupFlashMessages();

        // Setup form validation helpers
        this.setupFormValidation();

        // Setup loading states
        this.setupLoadingStates();

        // Setup smooth scrolling
        this.setupSmoothScrolling();

        // Setup navbar effects
        this.setupNavbarEffects();
    },

    // Initialize components
    initializeComponents: function() {
        // Initialize tooltips if Bootstrap is available
        if (typeof bootstrap !== 'undefined' && bootstrap.Tooltip) {
            var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
            var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
                return new bootstrap.Tooltip(tooltipTriggerEl);
            });
        }

        // Initialize popovers if Bootstrap is available
        if (typeof bootstrap !== 'undefined' && bootstrap.Popover) {
            var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
            var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
                return new bootstrap.Popover(popoverTriggerEl);
            });
        }

        // Initialize AOS (Animate On Scroll) alternative
        this.initializeScrollReveal();
    },
    
    // Initialize animations
    initializeAnimations: function() {
        // Add staggered animations to cards
        const cards = document.querySelectorAll('.card');
        cards.forEach((card, index) => {
            card.classList.add('animate-fade-in-up');
            card.style.animationDelay = (index * 0.1) + 's';
        });

        // Add hover effects to buttons
        const buttons = document.querySelectorAll('.btn');
        buttons.forEach(button => {
            button.addEventListener('mouseenter', this.buttonHoverIn);
            button.addEventListener('mouseleave', this.buttonHoverOut);
        });

        // Add gallery image animations
        const galleryImages = document.querySelectorAll('.gallery-image');
        galleryImages.forEach((img, index) => {
            img.style.animationDelay = (index * 0.1) + 's';
            img.classList.add('animate-scale-in');
        });
    },

    // Setup scroll animations
    setupScrollAnimations: function() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                }
            });
        }, observerOptions);

        // Observe elements for scroll animations
        const scrollElements = document.querySelectorAll('.scroll-reveal');
        scrollElements.forEach(el => observer.observe(el));
    },

    // Setup parallax effects
    setupParallaxEffects: function() {
        window.addEventListener('scroll', this.utils.throttle(() => {
            const scrolled = window.pageYOffset;
            const parallaxElements = document.querySelectorAll('.parallax');

            parallaxElements.forEach(element => {
                const speed = element.dataset.speed || 0.5;
                const yPos = -(scrolled * speed);
                element.style.transform = `translateY(${yPos}px)`;
            });
        }, 16));
    },

    // Setup navbar effects
    setupNavbarEffects: function() {
        const navbar = document.querySelector('.navbar');
        if (!navbar) return;

        window.addEventListener('scroll', this.utils.throttle(() => {
            if (window.scrollY > 100) {
                navbar.classList.add('navbar-scrolled');
            } else {
                navbar.classList.remove('navbar-scrolled');
            }
        }, 16));
    },

    // Setup smooth scrolling
    setupSmoothScrolling: function() {
        const links = document.querySelectorAll('a[href^="#"]');
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(link.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    },

    // Initialize scroll reveal
    initializeScrollReveal: function() {
        const elements = document.querySelectorAll('.card, .hero-content, .gallery-item');
        elements.forEach(el => {
            el.classList.add('scroll-reveal');
        });
    },

    // Button hover effects
    buttonHoverIn: function() {
        this.style.transform = 'translateY(-2px) scale(1.02)';
    },

    buttonHoverOut: function() {
        this.style.transform = 'translateY(0) scale(1)';
    },

    // Setup flash message auto-dismiss
    setupFlashMessages: function() {
        const flashMessages = document.querySelectorAll('.alert[data-bs-dismiss="alert"]');
        flashMessages.forEach(function(alert) {
            // Add entrance animation
            alert.classList.add('animate-fade-in-down');

            // Auto-dismiss success messages after 5 seconds
            if (alert.classList.contains('alert-success')) {
                setTimeout(function() {
                    alert.classList.add('animate-fade-in-up');
                    setTimeout(() => {
                        if (typeof bootstrap !== 'undefined' && bootstrap.Alert) {
                            const bsAlert = new bootstrap.Alert(alert);
                            bsAlert.close();
                        } else {
                            alert.style.display = 'none';
                        }
                    }, 300);
                }, 5000);
            }
        });
    },
    
    // Setup form validation helpers
    setupFormValidation: function() {
        const forms = document.querySelectorAll('.needs-validation');
        forms.forEach(function(form) {
            form.addEventListener('submit', function(event) {
                if (!form.checkValidity()) {
                    event.preventDefault();
                    event.stopPropagation();
                }
                form.classList.add('was-validated');
            });
        });
    },
    
    // Setup loading states for buttons
    setupLoadingStates: function() {
        const loadingButtons = document.querySelectorAll('[data-loading-text]');
        loadingButtons.forEach(function(button) {
            button.addEventListener('click', function() {
                const originalText = button.innerHTML;
                const loadingText = button.getAttribute('data-loading-text');
                
                button.innerHTML = loadingText;
                button.disabled = true;
                
                // Re-enable after 3 seconds (fallback)
                setTimeout(function() {
                    button.innerHTML = originalText;
                    button.disabled = false;
                }, 3000);
            });
        });
    },
    
    // Utility functions
    utils: {
        // Show loading spinner
        showLoading: function(element) {
            if (element) {
                element.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
                element.disabled = true;
            }
        },
        
        // Hide loading spinner
        hideLoading: function(element, originalText) {
            if (element) {
                element.innerHTML = originalText || 'Submit';
                element.disabled = false;
            }
        },
        
        // Format currency
        formatCurrency: function(amount, currency = 'USD') {
            return new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: currency
            }).format(amount);
        },
        
        // Format date
        formatDate: function(date, options = {}) {
            const defaultOptions = {
                year: 'numeric',
                month: 'long',
                day: 'numeric'
            };
            return new Intl.DateTimeFormat('en-US', {...defaultOptions, ...options}).format(new Date(date));
        },
        
        // Debounce function
        debounce: function(func, wait, immediate) {
            var timeout;
            return function() {
                var context = this, args = arguments;
                var later = function() {
                    timeout = null;
                    if (!immediate) func.apply(context, args);
                };
                var callNow = immediate && !timeout;
                clearTimeout(timeout);
                timeout = setTimeout(later, wait);
                if (callNow) func.apply(context, args);
            };
        },

        // Throttle function
        throttle: function(func, limit) {
            var inThrottle;
            return function() {
                var args = arguments;
                var context = this;
                if (!inThrottle) {
                    func.apply(context, args);
                    inThrottle = true;
                    setTimeout(() => inThrottle = false, limit);
                }
            }
        }
    }
};

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    window.TravelPlannerPro.init();
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = window.TravelPlannerPro;
}
