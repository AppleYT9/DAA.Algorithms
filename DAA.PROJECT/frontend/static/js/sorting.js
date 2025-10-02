// Sorting Algorithms Visualization JavaScript

class SortingVisualizer {
    constructor() {
        this.currentArray = [];
        this.isAnimating = false;
        this.animationSpeed = 300;
        this.comparisonChart = null;
        
        this.algorithmInfo = {
            bubble: {
                name: "Bubble Sort",
                description: "Bubble Sort repeatedly steps through the list, compares adjacent elements and swaps them if they're in the wrong order. The pass through the list is repeated until the list is sorted.",
                timeComplexity: "O(n²)",
                spaceComplexity: "O(1)",
                bestCase: "O(n)",
                avgCase: "O(n²)",
                worstCase: "O(n²)",
                spaceCase: "O(1)",
                useCase: "Educational purposes, small datasets"
            },
            merge: {
                name: "Merge Sort",
                description: "Merge Sort is a divide-and-conquer algorithm that divides the array into two halves, recursively sorts them, and then merges the sorted halves.",
                timeComplexity: "O(n log n)",
                spaceComplexity: "O(n)",
                bestCase: "O(n log n)",
                avgCase: "O(n log n)",
                worstCase: "O(n log n)",
                spaceCase: "O(n)",
                useCase: "Large datasets, stable sorting needed"
            },
            quick: {
                name: "Quick Sort",
                description: "Quick Sort picks a 'pivot' element and partitions the array around it, placing smaller elements before and larger elements after the pivot.",
                timeComplexity: "O(n log n)",
                spaceComplexity: "O(log n)",
                bestCase: "O(n log n)",
                avgCase: "O(n log n)",
                worstCase: "O(n²)",
                spaceCase: "O(log n)",
                useCase: "General purpose, in-place sorting"
            },
            heap: {
                name: "Heap Sort",
                description: "Heap Sort builds a max heap from the array and repeatedly extracts the maximum element, placing it at the end of the sorted portion.",
                timeComplexity: "O(n log n)",
                spaceComplexity: "O(1)",
                bestCase: "O(n log n)",
                avgCase: "O(n log n)",
                worstCase: "O(n log n)",
                spaceCase: "O(1)",
                useCase: "Guaranteed O(n log n), priority queues"
            }
        };
        
        this.initializeEventListeners();
        this.generateArray();
    }
    
    initializeEventListeners() {
        // Button event listeners
        document.getElementById('generateBtn').addEventListener('click', () => this.generateArray());
        document.getElementById('sortBtn').addEventListener('click', () => this.sortArray());
        document.getElementById('useCustomBtn').addEventListener('click', () => this.useCustomArray());
        document.getElementById('compareBtn').addEventListener('click', () => this.compareAlgorithms());
        
        // Algorithm selection change
        document.getElementById('algorithmSelect').addEventListener('change', () => this.updateAlgorithmInfo());
        
        // Initial algorithm info update
        this.updateAlgorithmInfo();
    }
    
    generateArray() {
        const size = parseInt(document.getElementById('arraySize').value);
        const dataType = document.getElementById('dataType').value;
        
        // Generate array based on data type
        fetch('/api/generate-data', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                type: dataType,
                size: size
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                this.showError(data.error);
                return;
            }
            
            this.currentArray = data.array;
            this.visualizeArray();
            this.hideResults();
        })
        .catch(error => {
            console.error('Error generating array:', error);
            this.showError('Failed to generate array');
        });
    }
    
    useCustomArray() {
        const customInput = document.getElementById('customArray').value.trim();
        
        if (!customInput) {
            this.showError('Please enter a custom array');
            return;
        }
        
        try {
            // Parse the comma-separated values
            const customArray = customInput.split(',').map(val => {
                const num = parseInt(val.trim());
                if (isNaN(num)) {
                    throw new Error(`Invalid number: ${val.trim()}`);
                }
                return num;
            });
            
            if (customArray.length === 0) {
                throw new Error('Array cannot be empty');
            }
            
            if (customArray.length > 100) {
                throw new Error('Array size cannot exceed 100 elements');
            }
            
            this.currentArray = customArray;
            this.visualizeArray();
            this.hideResults();
            
            // Clear the input
            document.getElementById('customArray').value = '';
            
        } catch (error) {
            this.showError(error.message);
        }
    }
    
    visualizeArray(highlightIndices = {}) {
        const container = document.getElementById('arrayVisualization');
        container.innerHTML = '';
        
        if (this.currentArray.length === 0) return;
        
        const maxValue = Math.max(...this.currentArray);
        const minValue = Math.min(...this.currentArray);
        const range = maxValue - minValue || 1;
        
        this.currentArray.forEach((value, index) => {
            const element = document.createElement('div');
            element.className = 'array-element';
            element.textContent = value;
            
            // Calculate height based on value (20% to 100% of container height)
            const heightPercentage = 20 + ((value - minValue) / range) * 80;
            element.style.height = `${heightPercentage}%`;
            
            // Apply highlighting based on algorithm state
            if (highlightIndices.comparing && highlightIndices.comparing.includes(index)) {
                element.classList.add('comparing');
            }
            if (highlightIndices.swapping && highlightIndices.swapping.includes(index)) {
                element.classList.add('swapping');
            }
            if (highlightIndices.sorted && highlightIndices.sorted.includes(index)) {
                element.classList.add('sorted');
            }
            
            container.appendChild(element);
        });
    }
    
    async sortArray() {
        if (this.isAnimating) return;
        if (this.currentArray.length === 0) {
            this.showError('Please generate an array first');
            return;
        }
        
        this.isAnimating = true;
        this.showProgress();
        
        const algorithm = document.getElementById('algorithmSelect').value;
        const sortBtn = document.getElementById('sortBtn');
        const originalText = sortBtn.innerHTML;
        
        sortBtn.innerHTML = '<span class="loading"></span> Sorting...';
        sortBtn.disabled = true;
        
        try {
            // Call the API to sort the array
            const response = await fetch('/api/sort', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    array: this.currentArray,
                    algorithm: algorithm
                })
            });
            
            const data = await response.json();
            
            if (data.error) {
                this.showError(data.error);
                return;
            }
            
            // Animate the sorting process
            await this.animateSorting(data);
            
            // Show results
            this.showResults(data.stats);
            
        } catch (error) {
            console.error('Error sorting array:', error);
            this.showError('Failed to sort array');
        } finally {
            this.isAnimating = false;
            sortBtn.innerHTML = originalText;
            sortBtn.disabled = false;
            this.hideProgress();
        }
    }
    
    async animateSorting(data) {
        // Simple animation: show the final sorted array
        // In a more advanced version, you could implement step-by-step animation
        
        const originalArray = [...this.currentArray];
        const sortedArray = data.sorted;
        
        // Animate elements moving to their final positions
        for (let i = 0; i < sortedArray.length; i++) {
            this.currentArray[i] = sortedArray[i];
            this.visualizeArray({
                sorted: Array.from({length: i + 1}, (_, idx) => idx)
            });
            
            // Update progress
            const progress = ((i + 1) / sortedArray.length) * 100;
            this.updateProgress(progress);
            
            await this.sleep(50);
        }
    }
    
    async compareAlgorithms() {
        if (this.currentArray.length === 0) {
            this.showError('Please generate an array first');
            return;
        }
        
        const compareBtn = document.getElementById('compareBtn');
        const originalText = compareBtn.innerHTML;
        compareBtn.innerHTML = '<span class="loading"></span> Comparing...';
        compareBtn.disabled = true;
        
        try {
            const algorithms = ['bubble', 'merge', 'quick', 'heap'];
            const results = {};
            
            // Sort with each algorithm
            for (const algorithm of algorithms) {
                const response = await fetch('/api/sort', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        array: [...this.currentArray],
                        algorithm: algorithm
                    })
                });
                
                const data = await response.json();
                if (!data.error) {
                    results[algorithm] = data.stats;
                }
            }
            
            this.displayComparison(results);
            
        } catch (error) {
            console.error('Error comparing algorithms:', error);
            this.showError('Failed to compare algorithms');
        } finally {
            compareBtn.innerHTML = originalText;
            compareBtn.disabled = false;
        }
    }
    
    displayComparison(results) {
        // Show comparison chart
        this.createComparisonChart(results);
        document.getElementById('comparisonResults').style.display = 'block';
        
        // Show comparison table
        this.createComparisonTable(results);
        document.getElementById('comparisonTable').style.display = 'block';
    }
    
    createComparisonChart(results) {
        const ctx = document.getElementById('comparisonChart').getContext('2d');
        
        if (this.comparisonChart) {
            this.comparisonChart.destroy();
        }
        
        const algorithms = Object.keys(results);
        const comparisons = algorithms.map(alg => results[alg].comparisons || 0);
        const swaps = algorithms.map(alg => results[alg].swaps || results[alg].merges || 0);
        
        this.comparisonChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: algorithms.map(alg => this.algorithmInfo[alg].name),
                datasets: [{
                    label: 'Comparisons',
                    data: comparisons,
                    backgroundColor: 'rgba(54, 162, 235, 0.8)',
                    borderColor: 'rgba(54, 162, 235, 1)',
                    borderWidth: 1
                }, {
                    label: 'Swaps/Merges',
                    data: swaps,
                    backgroundColor: 'rgba(255, 99, 132, 0.8)',
                    borderColor: 'rgba(255, 99, 132, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Algorithm Performance Comparison'
                    },
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Number of Operations'
                        }
                    }
                }
            }
        });
    }
    
    createComparisonTable(results) {
        const tbody = document.getElementById('comparisonTableBody');
        tbody.innerHTML = '';
        
        Object.keys(results).forEach(algorithm => {
            const stats = results[algorithm];
            const info = this.algorithmInfo[algorithm];
            
            const row = document.createElement('tr');
            row.innerHTML = `
                <td><strong>${info.name}</strong></td>
                <td>${info.timeComplexity}</td>
                <td>${info.spaceComplexity}</td>
                <td>${stats.comparisons || 0}</td>
                <td>${stats.swaps || stats.merges || 0}</td>
                <td>${(stats.time_taken * 1000).toFixed(2)}ms</td>
                <td>${info.useCase}</td>
            `;
            tbody.appendChild(row);
        });
    }
    
    updateAlgorithmInfo() {
        const algorithm = document.getElementById('algorithmSelect').value;
        const info = this.algorithmInfo[algorithm];
        
        document.getElementById('currentAlgorithm').textContent = `${info.name} Visualization`;
        document.getElementById('algorithmComplexity').textContent = `Time: ${info.timeComplexity}`;
        document.getElementById('spaceComplexity').textContent = `Space: ${info.spaceComplexity}`;
        document.getElementById('algorithmDescription').textContent = info.description;
        document.getElementById('bestCase').textContent = info.bestCase;
        document.getElementById('avgCase').textContent = info.avgCase;
        document.getElementById('worstCase').textContent = info.worstCase;
        document.getElementById('spaceCase').textContent = info.spaceCase;
    }
    
    showResults(stats) {
        document.getElementById('comparisons').textContent = stats.comparisons || 0;
        document.getElementById('swaps').textContent = stats.swaps || stats.merges || 0;
        document.getElementById('timeTaken').textContent = `${(stats.time_taken * 1000).toFixed(2)}ms`;
        document.getElementById('arraySize').textContent = this.currentArray.length;
        document.getElementById('resultsPanel').style.display = 'block';
    }
    
    hideResults() {
        document.getElementById('resultsPanel').style.display = 'none';
        document.getElementById('comparisonResults').style.display = 'none';
        document.getElementById('comparisonTable').style.display = 'none';
    }
    
    showProgress() {
        document.getElementById('sortingProgress').style.display = 'block';
    }
    
    hideProgress() {
        document.getElementById('sortingProgress').style.display = 'none';
    }
    
    updateProgress(percentage) {
        const progressBar = document.querySelector('#sortingProgress .progress-bar');
        progressBar.style.width = `${percentage}%`;
    }
    
    showError(message) {
        // Create a toast notification
        const toast = document.createElement('div');
        toast.className = 'alert alert-danger alert-dismissible fade show position-fixed';
        toast.style.cssText = 'top: 100px; right: 20px; z-index: 1050; min-width: 300px;';
        toast.innerHTML = `
            <strong>Error:</strong> ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(toast);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 5000);
    }
    
    sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Initialize the visualizer when the page loads
document.addEventListener('DOMContentLoaded', function() {
    new SortingVisualizer();
});
