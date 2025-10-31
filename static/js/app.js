// 3D/4D Mandelbrot Explorer - JavaScript

// DOM Elements
const renderBtn = document.getElementById('renderBtn');
const animateBtn = document.getElementById('animateBtn');
const resetBtn = document.getElementById('resetBtn');
const saveBtn = document.getElementById('saveBtn');
const status = document.getElementById('status');
const statusText = document.getElementById('statusText');
const renderDisplay = document.getElementById('renderDisplay');
const metadata = document.getElementById('metadata');
const metadataContent = document.getElementById('metadataContent');

// Control Elements
const renderType = document.getElementById('renderType');
const widthSlider = document.getElementById('width');
const maxIterations = document.getElementById('maxIterations');
const zoom = document.getElementById('zoom');
const centerX = document.getElementById('centerX');
const centerY = document.getElementById('centerY');
const rotation = document.getElementById('rotation');
const elevation = document.getElementById('elevation');
const colormap = document.getElementById('colormap');

// Display Elements
const resDisplay = document.getElementById('resDisplay');
const iterDisplay = document.getElementById('iterDisplay');
const zoomDisplay = document.getElementById('zoomDisplay');
const centerXDisplay = document.getElementById('centerXDisplay');
const centerYDisplay = document.getElementById('centerYDisplay');
const rotationDisplay = document.getElementById('rotationDisplay');
const elevationDisplay = document.getElementById('elevationDisplay');

// State
let currentImageData = null;
let isRendering = false;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    updateAllDisplays();
});

// Setup Event Listeners
function setupEventListeners() {
    // Button listeners
    renderBtn.addEventListener('click', handleRender);
    animateBtn.addEventListener('click', handleAnimate);
    resetBtn.addEventListener('click', handleReset);
    saveBtn.addEventListener('click', handleSave);
    
    // Slider listeners with live updates
    widthSlider.addEventListener('input', () => {
        const value = parseInt(widthSlider.value);
        resDisplay.textContent = `${value}x${value}`;
    });
    
    maxIterations.addEventListener('input', () => {
        iterDisplay.textContent = maxIterations.value;
    });
    
    zoom.addEventListener('input', () => {
        zoomDisplay.textContent = `${parseFloat(zoom.value).toFixed(1)}x`;
    });
    
    centerX.addEventListener('input', () => {
        centerXDisplay.textContent = parseFloat(centerX.value).toFixed(1);
    });
    
    centerY.addEventListener('input', () => {
        centerYDisplay.textContent = parseFloat(centerY.value).toFixed(1);
    });
    
    rotation.addEventListener('input', () => {
        rotationDisplay.textContent = `${rotation.value}°`;
    });
    
    elevation.addEventListener('input', () => {
        elevationDisplay.textContent = `${elevation.value}°`;
    });
}

// Update all display values
function updateAllDisplays() {
    const width = parseInt(widthSlider.value);
    resDisplay.textContent = `${width}x${width}`;
    iterDisplay.textContent = maxIterations.value;
    zoomDisplay.textContent = `${parseFloat(zoom.value).toFixed(1)}x`;
    centerXDisplay.textContent = parseFloat(centerX.value).toFixed(1);
    centerYDisplay.textContent = parseFloat(centerY.value).toFixed(1);
    rotationDisplay.textContent = `${rotation.value}°`;
    elevationDisplay.textContent = `${elevation.value}°`;
}

// Show status message
function showStatus(message) {
    statusText.textContent = message;
    status.classList.remove('hidden');
}

// Hide status message
function hideStatus() {
    status.classList.add('hidden');
}

// Disable controls during rendering
function setControlsEnabled(enabled) {
    renderBtn.disabled = !enabled;
    animateBtn.disabled = !enabled;
    renderType.disabled = !enabled;
    widthSlider.disabled = !enabled;
    maxIterations.disabled = !enabled;
    zoom.disabled = !enabled;
    centerX.disabled = !enabled;
    centerY.disabled = !enabled;
    rotation.disabled = !enabled;
    elevation.disabled = !enabled;
    colormap.disabled = !enabled;
    isRendering = !enabled;
}

// Handle Render
async function handleRender() {
    if (isRendering) return;
    
    try {
        setControlsEnabled(false);
        showStatus('Rendering Mandelbrot set...');
        
        const params = {
            type: renderType.value,
            width: parseInt(widthSlider.value),
            height: parseInt(widthSlider.value),
            max_iterations: parseInt(maxIterations.value),
            zoom: parseFloat(zoom.value),
            center_x: parseFloat(centerX.value),
            center_y: parseFloat(centerY.value),
            colormap: colormap.value,
            rotation_angle: parseFloat(rotation.value),
            elevation: parseFloat(elevation.value)
        };
        
        const response = await fetch('/api/render', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(params)
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayImage(data.image);
            displayMetadata(data.metadata);
            currentImageData = data.image;
            saveBtn.disabled = false;
            showStatus('Render complete!');
            setTimeout(hideStatus, 2000);
        } else {
            throw new Error(data.error || 'Rendering failed');
        }
        
    } catch (error) {
        console.error('Render error:', error);
        showStatus(`Error: ${error.message}`);
        setTimeout(hideStatus, 3000);
    } finally {
        setControlsEnabled(true);
    }
}

// Handle Animation
async function handleAnimate() {
    if (isRendering) return;
    
    try {
        setControlsEnabled(false);
        showStatus('Generating animation... This may take a moment...');
        
        const params = {
            type: renderType.value,
            width: Math.min(parseInt(widthSlider.value), 300), // Limit for performance
            height: Math.min(parseInt(widthSlider.value), 300),
            max_iterations: Math.min(parseInt(maxIterations.value), 80),
            frames: 36,
            zoom: parseFloat(zoom.value),
            colormap: colormap.value
        };
        
        const response = await fetch('/api/animate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(params)
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayImage(data.animation);
            displayAnimationMetadata(data.metadata);
            currentImageData = data.animation;
            saveBtn.disabled = false;
            showStatus('Animation complete!');
            setTimeout(hideStatus, 2000);
        } else {
            throw new Error(data.error || 'Animation failed');
        }
        
    } catch (error) {
        console.error('Animation error:', error);
        showStatus(`Error: ${error.message}`);
        setTimeout(hideStatus, 3000);
    } finally {
        setControlsEnabled(true);
    }
}

// Display image in render area
function displayImage(imageData) {
    renderDisplay.innerHTML = `<img src="${imageData}" alt="Mandelbrot Render">`;
}

// Display metadata
function displayMetadata(meta) {
    const type = meta.type === '3d' ? '3D Complex' : '4D Quaternion';
    const html = `
        <p><strong>Type:</strong> ${type} Mandelbrot</p>
        <p><strong>Resolution:</strong> ${meta.width}x${meta.height}</p>
        <p><strong>Iterations:</strong> ${meta.max_iterations}</p>
        <p><strong>Zoom:</strong> ${meta.zoom}x</p>
        <p><strong>Center:</strong> (${meta.center[0].toFixed(2)}, ${meta.center[1].toFixed(2)})</p>
        <p><strong>Generated:</strong> ${new Date(meta.timestamp).toLocaleString()}</p>
    `;
    metadataContent.innerHTML = html;
    metadata.classList.remove('hidden');
}

// Display animation metadata
function displayAnimationMetadata(meta) {
    const type = meta.type === '3d' ? '3D Complex' : '4D Quaternion';
    const html = `
        <p><strong>Type:</strong> ${type} Mandelbrot Animation</p>
        <p><strong>Frames:</strong> ${meta.frames}</p>
        <p><strong>Generated:</strong> ${new Date(meta.timestamp).toLocaleString()}</p>
        <p><em>Note: Animation is an optimized GIF with rotating view</em></p>
    `;
    metadataContent.innerHTML = html;
    metadata.classList.remove('hidden');
}

// Handle Reset
function handleReset() {
    // Reset all controls to defaults
    renderType.value = '3d';
    widthSlider.value = 400;
    maxIterations.value = 100;
    zoom.value = 1.0;
    centerX.value = 0;
    centerY.value = 0;
    rotation.value = 45;
    elevation.value = 30;
    colormap.value = 'viridis';
    
    updateAllDisplays();
    
    // Clear display
    renderDisplay.innerHTML = `
        <div class="placeholder">
            <div class="placeholder-icon">🌀</div>
            <p>Configure parameters and click "Render" to generate visualization</p>
            <p class="hint">Try exploring different zoom levels and coordinates!</p>
        </div>
    `;
    
    metadata.classList.add('hidden');
    saveBtn.disabled = true;
    currentImageData = null;
}

// Handle Save
function handleSave() {
    if (!currentImageData) return;
    
    // Create a timestamp for the filename
    const now = new Date();
    const timestamp = now.toISOString().replace(/[:.]/g, '-').slice(0, -5);
    const filename = `mandelbrot_${renderType.value}_${timestamp}.png`;
    
    // Create a temporary link and trigger download
    const link = document.createElement('a');
    link.href = currentImageData;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey) {
        switch(e.key) {
            case 'Enter':
                e.preventDefault();
                if (!isRendering) handleRender();
                break;
            case 's':
                e.preventDefault();
                if (currentImageData) handleSave();
                break;
            case 'r':
                e.preventDefault();
                handleReset();
                break;
        }
    }
});

// Show keyboard shortcuts hint
console.log('%c🚀 Keyboard Shortcuts:', 'color: #6366f1; font-weight: bold; font-size: 14px;');
console.log('%cCtrl/Cmd + Enter: Render', 'color: #8b5cf6;');
console.log('%cCtrl/Cmd + S: Save Image', 'color: #8b5cf6;');
console.log('%cCtrl/Cmd + R: Reset', 'color: #8b5cf6;');
