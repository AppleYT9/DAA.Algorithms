// Main JavaScript for DAA Algorithms Visualization

// Global utilities and shared functions
class Utils {
    static showToast(message, type = 'info') {
        const toastContainer = this.getOrCreateToastContainer();
        
        const toast = document.createElement('div');
        toast.className = `alert alert-${type} alert-dismissible fade show`;
        toast.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        toastContainer.appendChild(toast);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 5000);
    }
    
    static getOrCreateToastContainer() {
        let container = document.getElementById('toast-container');
        if (!container) {
            container = document.createElement('div');
            container.id = 'toast-container';
            container.className = 'position-fixed';
            container.style.cssText = 'top: 100px; right: 20px; z-index: 1050; min-width: 300px;';
            document.body.appendChild(container);
        }
        return container;
    }
    
    static formatNumber(num) {
        if (num >= 1000000) {
            return (num / 1000000).toFixed(1) + 'M';
        } else if (num >= 1000) {
            return (num / 1000).toFixed(1) + 'K';
        }
        return num.toString();
    }
    
    static formatTime(seconds) {
        if (seconds < 0.001) {
            return (seconds * 1000000).toFixed(0) + 'μs';
        } else if (seconds < 1) {
            return (seconds * 1000).toFixed(2) + 'ms';
        } else {
            return seconds.toFixed(3) + 's';
        }
    }
    
    static generateRandomArray(size, min = 1, max = 100) {
        return Array.from({length: size}, () => 
            Math.floor(Math.random() * (max - min + 1)) + min
        );
    }
    
    static generateSortedArray(size, min = 1) {
        return Array.from({length: size}, (_, i) => min + i);
    }
    
    static generateReverseSortedArray(size, max = 100) {
        return Array.from({length: size}, (_, i) => max - i);
    }
    
    static async apiCall(url, data = null, method = 'GET') {
        try {
            const options = {
                method: method,
                headers: {
                    'Content-Type': 'application/json',
                }
            };
            
            if (data && method !== 'GET') {
                options.body = JSON.stringify(data);
            }
            
            const response = await fetch(url, options);
            const result = await response.json();
            
            if (!response.ok) {
                throw new Error(result.error || 'API request failed');
            }
            
            return result;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }
}

// Animation helpers
class AnimationHelper {
    static async animateElement(element, animation, duration = 300) {
        return new Promise((resolve) => {
            element.style.animation = `${animation} ${duration}ms ease-in-out`;
            
            setTimeout(() => {
                element.style.animation = '';
                resolve();
            }, duration);
        });
    }
    
    static highlightElement(element, className = 'highlight', duration = 1000) {
        element.classList.add(className);
        
        setTimeout(() => {
            element.classList.remove(className);
        }, duration);
    }
    
    static async typeWriter(element, text, speed = 50) {
        element.textContent = '';
        
        for (let i = 0; i < text.length; i++) {
            element.textContent += text.charAt(i);
            await new Promise(resolve => setTimeout(resolve, speed));
        }
    }
    
    static createRippleEffect(element, x, y) {
        const ripple = document.createElement('span');
        const rect = element.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        
        ripple.style.cssText = `
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.6);
            transform: scale(0);
            animation: ripple 0.6s linear;
            left: ${x - rect.left - size / 2}px;
            top: ${y - rect.top - size / 2}px;
            width: ${size}px;
            height: ${size}px;
        `;
        
        element.style.position = 'relative';
        element.style.overflow = 'hidden';
        element.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 600);
    }
}

// Chart utilities
class ChartHelper {
    static createLineChart(ctx, data, options = {}) {
        return new Chart(ctx, {
            type: 'line',
            data: data,
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    x: {
                        title: {
                            display: true,
                            text: options.xLabel || 'X Axis'
                        }
                    },
                    y: {
                        title: {
                            display: true,
                            text: options.yLabel || 'Y Axis'
                        },
                        type: options.yScale || 'linear'
                    }
                },
                animation: {
                    duration: 1000,
                    easing: 'easeInOutQuart'
                },
                ...options.chartOptions
            }
        });
    }
    
    static createBarChart(ctx, data, options = {}) {
        return new Chart(ctx, {
            type: 'bar',
            data: data,
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    x: {
                        title: {
                            display: true,
                            text: options.xLabel || 'Categories'
                        }
                    },
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: options.yLabel || 'Values'
                        }
                    }
                },
                animation: {
                    duration: 1000,
                    easing: 'easeInOutQuart'
                },
                ...options.chartOptions
            }
        });
    }
}

// Code syntax highlighting helper
class CodeHighlighter {
    static highlightPython(code) {
        // Simple Python syntax highlighting
        return code
            .replace(/\b(def|class|if|else|elif|for|while|return|import|from|try|except|finally)\b/g, 
                '<span class="keyword">$1</span>')
            .replace(/\b(True|False|None)\b/g, 
                '<span class="boolean">$1</span>')
            .replace(/\b(\d+)\b/g, 
                '<span class="number">$1</span>')
            .replace(/(["'])((?:\\.|(?!\1)[^\\])*?)\1/g, 
                '<span class="string">$1$2$1</span>')
            .replace(/(#.*$)/gm, 
                '<span class="comment">$1</span>');
    }
    
    static addLineNumbers(code) {
        const lines = code.split('\n');
        return lines.map((line, index) => 
            `<span class="line-number">${index + 1}</span>${line}`
        ).join('\n');
    }
}

// Performance monitor
class PerformanceMonitor {
    constructor() {
        this.metrics = {};
    }
    
    start(label) {
        this.metrics[label] = {
            startTime: performance.now(),
            startMemory: this.getMemoryUsage()
        };
    }
    
    end(label) {
        if (!this.metrics[label]) {
            console.warn(`No performance metric started for: ${label}`);
            return null;
        }
        
        const endTime = performance.now();
        const endMemory = this.getMemoryUsage();
        
        const result = {
            duration: endTime - this.metrics[label].startTime,
            memoryDelta: endMemory - this.metrics[label].startMemory,
            label: label
        };
        
        delete this.metrics[label];
        return result;
    }
    
    getMemoryUsage() {
        return performance.memory ? performance.memory.usedJSHeapSize : 0;
    }
    
    logResult(result) {
        console.log(`Performance [${result.label}]: ${result.duration.toFixed(2)}ms, Memory: ${result.memoryDelta} bytes`);
    }
}

// Global instances
window.utils = Utils;
window.animationHelper = AnimationHelper;
window.chartHelper = ChartHelper;
window.codeHighlighter = CodeHighlighter;
window.performanceMonitor = new PerformanceMonitor();

// Initialize global event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Add ripple effect to buttons
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function(e) {
            AnimationHelper.createRippleEffect(this, e.clientX, e.clientY);
        });
    });
    
    // Add smooth scrolling to navigation links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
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
    
    // Add loading states to forms
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="loading"></span> Loading...';
            }
        });
    });
    
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Add intersection observer for animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate__animated', 'animate__fadeInUp');
            }
        });
    }, observerOptions);
    
    // Observe elements with animation class
    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el);
    });
});

// Add CSS for additional animations and effects
const additionalStyles = `
    @keyframes ripple {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    .keyword { color: #0066cc; font-weight: bold; }
    .boolean { color: #cc6600; }
    .number { color: #009900; }
    .string { color: #cc0000; }
    .comment { color: #666666; font-style: italic; }
    .line-number { 
        color: #999; 
        margin-right: 1em; 
        user-select: none;
        display: inline-block;
        width: 3em;
        text-align: right;
    }
    
    .highlight {
        background: linear-gradient(45deg, #ffd700, #ffed4e);
        animation: highlight-pulse 0.5s ease-in-out;
    }
    
    @keyframes highlight-pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
`;

// Inject additional styles
const styleSheet = document.createElement('style');
styleSheet.textContent = additionalStyles;
document.head.appendChild(styleSheet);
