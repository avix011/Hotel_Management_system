// ============================================================================
// HOTEL MANAGEMENT SYSTEM - MAIN JAVASCRIPT
// ============================================================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips if Bootstrap tooltips are used
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers if Bootstrap popovers are used
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
});

// ============================================================================
// Alert System
// ============================================================================

/**
 * Display a toast alert message
 * @param {string} message - Alert message
 * @param {string} type - Alert type (success, danger, warning, info)
 * @param {number} timeout - Auto-hide timeout in milliseconds
 */
function showAlert(message, type = 'info', timeout = 4000) {
    const alertContainer = document.getElementById('alertContainer') || createAlertContainer();
    
    const alertId = 'alert-' + Date.now();
    const alertHTML = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert" style="position: fixed; top: 20px; right: 20px; width: 350px; z-index: 1000;">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    alertContainer.insertAdjacentHTML('beforeend', alertHTML);
    
    if (timeout > 0) {
        setTimeout(() => {
            const alert = document.getElementById(alertId);
            if (alert) {
                alert.remove();
            }
        }, timeout);
    }
}

/**
 * Create alert container if it doesn't exist
 */
function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alertContainer';
    document.body.appendChild(container);
    return container;
}

// ============================================================================
// Data Formatting Functions
// ============================================================================

/**
 * Format date to DD-MM-YYYY
 * @param {string} dateString - Date string
 * @returns {string} Formatted date
 */
function formatDate(dateString) {
    const options = { year: 'numeric', month: '2-digit', day: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-IN', options);
}

/**
 * Format currency
 * @param {number} amount - Amount to format
 * @returns {string} Formatted currency
 */
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR'
    }).format(amount);
}

/**
 * Format phone number
 * @param {string} phone - Phone number
 * @returns {string} Formatted phone
 */
function formatPhoneNumber(phone) {
    if (!phone) return '';
    const cleaned = phone.replace(/\D/g, '');
    if (cleaned.length === 10) {
        return `${cleaned.substring(0, 5)} ${cleaned.substring(5)}`;
    }
    return phone;
}

// ============================================================================
// Validation Functions
// ============================================================================

/**
 * Validate email address
 * @param {string} email - Email to validate
 * @returns {boolean}
 */
function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Validate phone number
 * @param {string} phone - Phone to validate
 * @returns {boolean}
 */
function validatePhone(phone) {
    const phoneRegex = /^[0-9]{10}$/;
    return phoneRegex.test(phone.replace(/\D/g, ''));
}

/**
 * Validate GST number
 * @param {string} gst - GST number to validate
 * @returns {boolean}
 */
function validateGST(gst) {
    const gstRegex = /^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$/;
    return gstRegex.test(gst);
}

// ============================================================================
// API Request Functions
// ============================================================================

/**
 * Make API request with error handling
 * @param {string} url - API endpoint
 * @param {object} options - Fetch options
 * @returns {Promise} API response
 */
async function apiRequest(url, options = {}) {
    try {
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        showAlert('An error occurred. Please try again.', 'danger');
        throw error;
    }
}

/**
 * GET request
 * @param {string} url - API endpoint
 * @returns {Promise} API response
 */
async function apiGet(url) {
    return apiRequest(url, { method: 'GET' });
}

/**
 * POST request
 * @param {string} url - API endpoint
 * @param {object} data - Request data
 * @returns {Promise} API response
 */
async function apiPost(url, data) {
    return apiRequest(url, {
        method: 'POST',
        body: JSON.stringify(data)
    });
}

/**
 * PUT request
 * @param {string} url - API endpoint
 * @param {object} data - Request data
 * @returns {Promise} API response
 */
async function apiPut(url, data) {
    return apiRequest(url, {
        method: 'PUT',
        body: JSON.stringify(data)
    });
}

/**
 * DELETE request
 * @param {string} url - API endpoint
 * @returns {Promise} API response
 */
async function apiDelete(url) {
    return apiRequest(url, { method: 'DELETE' });
}

// ============================================================================
// Utility Functions
// ============================================================================

/**
 * Check if array is empty
 * @param {array} arr - Array to check
 * @returns {boolean}
 */
function isEmpty(arr) {
    return !arr || arr.length === 0;
}

/**
 * Deep clone an object
 * @param {object} obj - Object to clone
 * @returns {object} Cloned object
 */
function deepClone(obj) {
    return JSON.parse(JSON.stringify(obj));
}

/**
 * Sort array of objects by property
 * @param {array} arr - Array to sort
 * @param {string} property - Property to sort by
 * @param {string} order - Sort order (asc/desc)
 * @returns {array} Sorted array
 */
function sortBy(arr, property, order = 'asc') {
    return arr.sort((a, b) => {
        if (order === 'desc') {
            return b[property] > a[property] ? 1 : -1;
        }
        return a[property] > b[property] ? 1 : -1;
    });
}

/**
 * Filter array of objects
 * @param {array} arr - Array to filter
 * @param {function} callback - Filter callback
 * @returns {array} Filtered array
 */
function filterArray(arr, callback) {
    return arr.filter(callback);
}

/**
 * Debounce function
 * @param {function} func - Function to debounce
 * @param {number} wait - Wait time in milliseconds
 * @returns {function} Debounced function
 */
function debounce(func, wait) {
    let timeout;
    return function(...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func.apply(this, args), wait);
    };
}

/**
 * Throttle function
 * @param {function} func - Function to throttle
 * @param {number} limit - Limit time in milliseconds
 * @returns {function} Throttled function
 */
function throttle(func, limit) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// ============================================================================
// Table Functions
// ============================================================================

/**
 * Generate table from data
 * @param {array} data - Data array
 * @param {array} columns - Column definitions
 * @returns {string} HTML table
 */
function generateTable(data, columns) {
    let html = '<table class="table"><thead><tr>';
    
    columns.forEach(col => {
        html += `<th>${col.label}</th>`;
    });
    
    html += '</tr></thead><tbody>';
    
    data.forEach(row => {
        html += '<tr>';
        columns.forEach(col => {
            html += `<td>${row[col.field]}</td>`;
        });
        html += '</tr>';
    });
    
    html += '</tbody></table>';
    return html;
}

/**
 * Export table to CSV
 * @param {string} tableId - Table element ID
 * @param {string} filename - Output filename
 */
function exportTableToCSV(tableId, filename) {
    const table = document.getElementById(tableId);
    let csv = [];
    
    // Get headers
    const headers = table.querySelectorAll('th');
    const headerArray = [];
    headers.forEach(header => {
        headerArray.push(header.textContent);
    });
    csv.push(headerArray.join(','));
    
    // Get rows
    const rows = table.querySelectorAll('tbody tr');
    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        const rowArray = [];
        cells.forEach(cell => {
            rowArray.push(cell.textContent);
        });
        csv.push(rowArray.join(','));
    });
    
    // Download CSV
    const csvContent = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv.join('\n'));
    const link = document.createElement('a');
    link.setAttribute('href', csvContent);
    link.setAttribute('download', filename || 'export.csv');
    link.click();
}

// ============================================================================
// Form Functions
// ============================================================================

/**
 * Get form data as object
 * @param {string} formId - Form element ID
 * @returns {object} Form data
 */
function getFormData(formId) {
    const form = document.getElementById(formId);
    const formData = new FormData(form);
    return Object.fromEntries(formData);
}

/**
 * Reset form
 * @param {string} formId - Form element ID
 */
function resetForm(formId) {
    document.getElementById(formId).reset();
}

/**
 * Show form error
 * @param {string} fieldId - Field element ID
 * @param {string} message - Error message
 */
function showFormError(fieldId, message) {
    const field = document.getElementById(fieldId);
    field.classList.add('is-invalid');
    
    let errorDiv = field.nextElementSibling;
    if (!errorDiv || !errorDiv.classList.contains('invalid-feedback')) {
        errorDiv = document.createElement('div');
        errorDiv.classList.add('invalid-feedback');
        field.parentNode.insertBefore(errorDiv, field.nextSibling);
    }
    
    errorDiv.textContent = message;
}

/**
 * Clear form error
 * @param {string} fieldId - Field element ID
 */
function clearFormError(fieldId) {
    const field = document.getElementById(fieldId);
    field.classList.remove('is-invalid');
    
    const errorDiv = field.nextElementSibling;
    if (errorDiv && errorDiv.classList.contains('invalid-feedback')) {
        errorDiv.remove();
    }
}

// ============================================================================
// Confirmation Dialog
// ============================================================================

/**
 * Show confirmation dialog
 * @param {string} message - Confirmation message
 * @param {function} onConfirm - Callback on confirm
 * @param {function} onCancel - Callback on cancel
 */
function showConfirmation(message, onConfirm, onCancel) {
    if (confirm(message)) {
        onConfirm();
    } else {
        if (onCancel) onCancel();
    }
}

// ============================================================================
// Local Storage Functions
// ============================================================================

/**
 * Set item in local storage
 * @param {string} key - Storage key
 * @param {any} value - Value to store
 */
function setStorageItem(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
}

/**
 * Get item from local storage
 * @param {string} key - Storage key
 * @returns {any} Stored value
 */
function getStorageItem(key) {
    const value = localStorage.getItem(key);
    return value ? JSON.parse(value) : null;
}

/**
 * Remove item from local storage
 * @param {string} key - Storage key
 */
function removeStorageItem(key) {
    localStorage.removeItem(key);
}

/**
 * Clear all local storage
 */
function clearStorage() {
    localStorage.clear();
}

// ============================================================================
// Session Storage Functions
// ============================================================================

/**
 * Set item in session storage
 * @param {string} key - Storage key
 * @param {any} value - Value to store
 */
function setSessionItem(key, value) {
    sessionStorage.setItem(key, JSON.stringify(value));
}

/**
 * Get item from session storage
 * @param {string} key - Storage key
 * @returns {any} Stored value
 */
function getSessionItem(key) {
    const value = sessionStorage.getItem(key);
    return value ? JSON.parse(value) : null;
}

console.log('Hotel Management System - Script Loaded Successfully');
